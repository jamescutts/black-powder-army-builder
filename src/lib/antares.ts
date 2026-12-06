import type { AntaresArmyOption, AntaresList, AntaresUnit, AntaresUpgrade, FlCount, Nation } from "@/data/types";
import type { AntaresRoster, AntaresRosterUnit } from "@/types/army";

// Beyond the Gates of Antares army selection, from Antares 2's "Playing the Game": the game's size sets its Force
// Level, and the Force Level sets how many of each unit the army's selector allows.

/** Common game sizes, by the names Playing the Game gives them */
export const FORCE_SIZES = [
  { label: "Scout Force", points: 50 },
  { label: "Skirmish Force", points: 75 },
  { label: "Exploration Force", points: 100 },
  { label: "Incursion Force", points: 125 },
  { label: "Invasion Force", points: 150 },
  { label: "Conquest Force", points: 200 },
];

export const DEFAULT_SIZE = 100;

/** The Force Level for a game of this many points: FL1 to 85, FL2 to 135, FL3 to 170, FL4 to 200, then one per 50 */
export function forceLevel(points: number): number {
  if (points <= 85) return 1;
  if (points <= 135) return 2;
  if (points <= 170) return 3;
  if (points <= 200) return 4;
  return 4 + Math.ceil((points - 200) / 50);
}

/** A count at this Force Level; ½×FL rounds up */
export function countAt(count: FlCount, fl: number): number {
  switch (count) {
    case "FL":
      return fl;
    case "2FL":
      return 2 * fl;
    case "halfFL":
      return Math.ceil(fl / 2);
    case "FL+1":
      return fl + 1;
    default:
      return count;
  }
}

/** A count as the list writes it, e.g. "½×FL" */
export function countLabel(count: FlCount): string {
  switch (count) {
    case "FL":
      return "FL";
    case "2FL":
      return "2×FL";
    case "halfFL":
      return "½×FL";
    case "FL+1":
      return "1+FL";
    default:
      return String(count);
  }
}

export const unitOf = (list: AntaresList, id: string) => list.units.find((u) => u.id === id);
export const upgradeOf = (unit: AntaresUnit, id: string) => unit.upgrades?.find((u) => u.id === id);

/** A unit's points with its upgrades */
export function antaresUnitCost(unit: AntaresUnit, line: AntaresRosterUnit): number {
  return (
    unit.cost +
    Object.entries(line.upgrades ?? {}).reduce((s, [id, n]) => s + (upgradeOf(unit, id)?.cost ?? 0) * n, 0)
  );
}

/** Army Options the army's units give it free, e.g. a NuHu's IMTel Boost */
export function grantedOptions(list: AntaresList, roster: AntaresRoster): Record<string, number> {
  const granted: Record<string, number> = {};
  const add = (g?: Record<string, number>) => {
    for (const [id, n] of Object.entries(g ?? {})) granted[id] = (granted[id] ?? 0) + n;
  };
  for (const line of roster.units) {
    const unit = unitOf(list, line.unitId);
    if (!unit) continue;
    add(unit.grantsOptions);
    for (const [id, n] of Object.entries(line.upgrades ?? {})) if (n > 0) add(upgradeOf(unit, id)?.grantsOptions);
  }
  return granted;
}

/** How many of an option are free and how many paid for, the free ones first, all within its maximum */
export function optionSplit(option: AntaresArmyOption, taken: number, granted: number, fl: number) {
  const max = countAt(option.max, fl);
  const free = Math.min(granted, max);
  return { max, free, paid: Math.max(0, taken - free) };
}

/** Points for the army's paid-for Army Options */
export function optionsTotal(list: AntaresList, roster: AntaresRoster): number {
  const fl = forceLevel(roster.size);
  const granted = grantedOptions(list, roster);
  return list.armyOptions.reduce((s, o) => {
    const { paid } = optionSplit(o, roster.options?.[o.id] ?? 0, granted[o.id] ?? 0, fl);
    return s + Math.ceil(paid / (o.per ?? 1)) * o.cost;
  }, 0);
}

export function unitsTotal(list: AntaresList, roster: AntaresRoster): number {
  return roster.units.reduce((s, l) => {
    const unit = unitOf(list, l.unitId);
    return s + (unit ? antaresUnitCost(unit, l) : 0);
  }, 0);
}

export function antaresTotal(list: AntaresList, roster: AntaresRoster): number {
  return unitsTotal(list, roster) + optionsTotal(list, roster);
}

/** How many of each unit id the army has */
function counts(roster: AntaresRoster): Map<string, number> {
  const c = new Map<string, number>();
  for (const l of roster.units) c.set(l.unitId, (c.get(l.unitId) ?? 0) + 1);
  return c;
}

/** The most of a unit the selector allows at this Force Level: Infinity for no limit, 0 for none */
export function unitMax(list: AntaresList, roster: AntaresRoster, unit: AntaresUnit): number {
  const fl = forceLevel(roster.size);
  const limit = unit.limits[roster.selector];
  if (!limit || limit.none) return 0;
  if (unit.minFL && fl < unit.minFL) return 0;
  let max = limit.max === undefined ? Infinity : countAt(limit.max, fl);
  if (limit.perUnit) {
    const c = counts(roster);
    max = Math.min(max, limit.perUnit.reduce((s, id) => s + (c.get(id) ?? 0), 0));
  }
  if (unit.unique) max = Math.min(max, 1);
  return max;
}

export function unitMin(roster: AntaresRoster, unit: AntaresUnit): number {
  const limit = unit.limits[roster.selector];
  return limit?.min === undefined || limit.none ? 0 : countAt(limit.min, forceLevel(roster.size));
}

/** The restriction as the list prints it for this selector, e.g. "FL+", "0–½×FL" or "0–1 per Strike Squad" */
export function limitLabel(list: AntaresList, selector: string, unit: AntaresUnit): string {
  const limit = unit.limits[selector];
  if (!limit || limit.none) return "None";
  if (limit.perUnit) {
    const names = limit.perUnit.length > 2 ? "infantry unit" : limit.perUnit.map((id) => unitOf(list, id)?.name ?? id).join(" or ");
    return `0–1 per ${names}`;
  }
  const min = limit.min === undefined ? "0" : countLabel(limit.min);
  if (limit.max === undefined) return `${min}+`;
  return `${min}–${countLabel(limit.max)}`;
}

/** Why an upgrade can't be taken (more) on this unit, or null when it can */
export function upgradeBlocked(
  list: AntaresList,
  roster: AntaresRoster,
  unit: AntaresUnit,
  line: AntaresRosterUnit,
  upgrade: AntaresUpgrade
): string | null {
  const fl = forceLevel(roster.size);
  if (upgrade.minFL && fl < upgrade.minFL) return `FL${upgrade.minFL}+ only`;
  if (upgrade.selectors && !upgrade.selectors.includes(roster.selector)) {
    const names = upgrade.selectors.map((s) => list.selectors.find((x) => x.id === s)?.name ?? s);
    return `${names.join(" or ")} only`;
  }
  if (upgrade.requires && !(line.upgrades?.[upgrade.requires] ?? 0)) {
    return `Needs ${upgradeOf(unit, upgrade.requires)?.label ?? upgrade.requires}`;
  }
  if (upgrade.group) {
    const other = unit.upgrades?.find((u) => u.group === upgrade.group && u.id !== upgrade.id && (line.upgrades?.[u.id] ?? 0) > 0);
    if (other) return `Not with ${other.label}`;
  }
  if (upgrade.oncePerArmy && !(line.upgrades?.[upgrade.id] ?? 0)) {
    const elsewhere = roster.units.some((l) => l.key !== line.key && l.unitId === unit.id && (l.upgrades?.[upgrade.id] ?? 0) > 0);
    if (elsewhere) return "Once in the army";
  }
  return null;
}

export const upgradeMax = (upgrade: AntaresUpgrade, fl: number) => countAt(upgrade.max ?? 1, fl);

/** Limited Choice units allowed: 1 in 4 of the army's units */
export const limitedChoiceMax = (roster: AntaresRoster) => Math.floor(roster.units.length / 4);

export interface AntaresIssue {
  /** "todo" for what the army still needs (an unfinished list isn't a mistake); "error" for what breaks the rules */
  level: "error" | "todo";
  message: string;
  /** The unit line it's about, when it's about one */
  key?: string;
}

/** Everything that breaks the list's rules, for the roster's checks */
export function antaresIssues(list: AntaresList, roster: AntaresRoster): AntaresIssue[] {
  const issues: AntaresIssue[] = [];
  const fl = forceLevel(roster.size);
  const selector = list.selectors.find((s) => s.id === roster.selector);
  const c = counts(roster);
  const total = antaresTotal(list, roster);

  if (total > roster.size) issues.push({ level: "error", message: `${total} points is over the game's ${roster.size}.` });

  for (const unit of list.units) {
    const n = c.get(unit.id) ?? 0;
    const min = unitMin(roster, unit);
    if (n < min) issues.push({ level: "todo", message: `A ${selector?.name ?? "force"} at FL${fl} needs at least ${min} ${unit.name}${min > 1 ? "s" : ""} (has ${n}).` });
    if (n === 0) continue;
    if (unit.minFL && fl < unit.minFL) {
      issues.push({ level: "error", message: `${unit.name} can only be taken at FL${unit.minFL} or above.` });
      continue;
    }
    const max = unitMax(list, roster, unit);
    if (n > max) {
      issues.push({
        level: "error",
        message:
          max === 0
            ? `${selector?.name ?? "This force"} can't take ${unit.name}.`
            : `At most ${max} ${unit.name}${max > 1 ? "s" : ""} (${limitLabel(list, roster.selector, unit)}); has ${n}.`,
      });
    }
  }

  if (selector) {
    const core = selector.core.unitIds.reduce((s, id) => s + (c.get(id) ?? 0), 0);
    const need = fl + selector.core.extra;
    if (core < need) {
      const names = selector.core.unitIds.map((id) => unitOf(list, id)?.name ?? id).join(", ");
      issues.push({ level: "todo", message: `Needs ${need} core units at FL${fl} from ${names} (has ${core}).` });
    }
  }

  const limited = roster.units.filter((l) => unitOf(list, l.unitId)?.limitedChoice).length;
  if (limited > limitedChoiceMax(roster)) {
    issues.push({
      level: "error",
      message: `Only 1 in 4 units may be Limited Choice: ${limited} of ${roster.units.length} units are, so it needs ${limited * 4} units in all.`,
    });
  }

  // Upgrades: a unit's own limits, and those only one in the army may take
  for (const line of roster.units) {
    const unit = unitOf(list, line.unitId);
    if (!unit) continue;
    for (const [id, n] of Object.entries(line.upgrades ?? {})) {
      const upgrade = upgradeOf(unit, id);
      if (!upgrade || n <= 0) continue;
      if (upgrade.minFL && fl < upgrade.minFL) issues.push({ level: "error", key: line.key, message: `${upgrade.label} is FL${upgrade.minFL}+ only.` });
      if (upgrade.selectors && !upgrade.selectors.includes(roster.selector))
        issues.push({ level: "error", key: line.key, message: `${upgrade.label} isn't allowed in a ${selector?.name ?? "this force"}.` });
      if (n > upgradeMax(upgrade, fl)) issues.push({ level: "error", key: line.key, message: `${unit.name}: at most ${upgradeMax(upgrade, fl)} × ${upgrade.label}.` });
    }
  }
  for (const unit of list.units) {
    for (const upgrade of unit.upgrades ?? []) {
      if (!upgrade.oncePerArmy) continue;
      const n = roster.units.filter((l) => l.unitId === unit.id && (l.upgrades?.[upgrade.id] ?? 0) > 0).length;
      if (n > 1) issues.push({ level: "error", message: `Only one ${unit.name} in the army may take ${upgrade.label}.` });
    }
  }

  // Army Options: each within its maximum, and no more than 10% of the game's points between them
  const granted = grantedOptions(list, roster);
  for (const o of list.armyOptions) {
    const taken = roster.options?.[o.id] ?? 0;
    const { max } = optionSplit(o, taken, granted[o.id] ?? 0, fl);
    if (taken > max) issues.push({ level: "error", message: `At most ${max} × ${o.name} at FL${fl}.` });
  }
  const options = optionsTotal(list, roster);
  const optionsCap = Math.floor(roster.size / 10);
  if (options > optionsCap) issues.push({ level: "error", message: `Army Options cost ${options} points, more than 10% of the game (${optionsCap}).` });

  return issues;
}

/** A new, empty Antares army for this faction, in its first selector */
export function emptyAntares(list: AntaresList): AntaresRoster {
  return { selector: list.selectors[0].id, size: DEFAULT_SIZE, units: [], options: {} };
}

/**
 * A saved Antares army tidied against the current list: units, upgrades and options it no longer has are dropped,
 * and a selector it no longer has becomes its first
 */
export function tidyAntares(nation: Nation, saved: unknown): AntaresRoster | undefined {
  const list = nation.antares;
  if (!list) return undefined;
  const s = (saved ?? {}) as Partial<AntaresRoster>;
  const size = typeof s.size === "number" && s.size > 0 ? Math.min(1000, Math.round(s.size)) : DEFAULT_SIZE;
  const count = (n: unknown) => (typeof n === "number" && n > 0 ? Math.floor(n) : 0);
  const units = (Array.isArray(s.units) ? s.units : []).flatMap((l): AntaresRosterUnit[] => {
    const unit = l && typeof l.unitId === "string" ? unitOf(list, l.unitId) : undefined;
    if (!unit || typeof l.key !== "string") return [];
    const upgrades = Object.fromEntries(
      Object.entries(l.upgrades ?? {}).filter(([id, n]) => upgradeOf(unit, id) && count(n) > 0).map(([id, n]) => [id, count(n)])
    );
    const name = typeof l.name === "string" && l.name.trim() ? l.name.slice(0, 60) : undefined;
    return [{ key: l.key, unitId: unit.id, name, upgrades }];
  });
  const options = Object.fromEntries(
    Object.entries(s.options ?? {}).filter(([id, n]) => list.armyOptions.some((o) => o.id === id) && count(n) > 0).map(([id, n]) => [id, count(n)])
  );
  return {
    selector: list.selectors.some((x) => x.id === s.selector) ? s.selector! : list.selectors[0].id,
    size,
    units,
    options,
  };
}
