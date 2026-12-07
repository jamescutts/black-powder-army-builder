import type { Nation } from "@/data/types";
import type { RosterBrigadeInstance, RosterState, RosterUnitLine } from "@/types/army";
import { unitCost } from "@/lib/units";
import { brigadeUnitLines, freeLines, resolveLine, type LineContext } from "@/lib/options";
import { alliesOf } from "@/lib/allies";

/** Points for one line of the roster (a unit with its options, times how many), less any free credit */
export function lineTotal(nation: Nation, line: RosterUnitLine, ctx: LineContext = {}): number {
  const resolved = resolveLine(nation, line, ctx);
  if (!resolved) return 0;
  const cost = resolved.cost * line.qty;
  // A free unit costs nothing, never less: a downgrade on it doesn't take points off the rest of the army
  const credit = ctx.free?.get(line.key) ?? 0;
  return credit ? Math.max(0, cost - credit) : cost;
}

/** Points for a commander line (commanders take no options) */
function commanderTotal(nation: Nation, line: RosterUnitLine): number {
  const unit = nation.units.find((u) => u.id === line.unitId);
  return unit ? unitCost(unit, line.variantLabel) * line.qty : 0;
}

/** Every unit line in a brigade: its commander, its slots and the slots of its regiments */
function brigadeLines(instance: RosterBrigadeInstance): RosterUnitLine[] {
  return [
    ...(instance.commanderLine ? [instance.commanderLine] : []),
    ...brigadeUnitLines(instance).map(({ line }) => line),
  ];
}

/** A brigade's points. Pass the army's `freeLines` so a free unit in it isn't charged. */
export function brigadeTotal(nation: Nation, instance: RosterBrigadeInstance, free?: ReadonlyMap<string, number>): number {
  const bt = nation.brigades.find((b) => b.id === instance.brigadeTypeId);
  return (
    (instance.commanderLine ? commanderTotal(nation, instance.commanderLine) : 0) +
    brigadeUnitLines(instance).reduce(
      (s, { line, regiment }) => s + lineTotal(nation, line, { bt, regimentOptions: regiment?.options, free }),
      0
    )
  );
}

export function commandTotal(nation: Nation, roster: RosterState): number {
  return roster.commandItems.reduce((s, l) => s + commanderTotal(nation, l), 0);
}

/** The army's own points, without its allied contingents */
export function ownTotal(nation: Nation, roster: RosterState): number {
  const free = freeLines(nation, roster);
  return commandTotal(nation, roster) + roster.brigadeInstances.reduce((s, b) => s + brigadeTotal(nation, b, free), 0);
}

/** The army's points, its allied contingents' included */
export function rosterTotal(nation: Nation, roster: RosterState): number {
  return ownTotal(nation, roster) + alliesTotal(roster);
}

/** Its allied contingents' points, each priced by its own list */
export function alliesTotal(roster: RosterState): number {
  return alliesOf(roster).reduce((s, a) => s + ownTotal(a.nation, a.roster), 0);
}

/** How many unit lines the army has, command included */
export function unitCount(roster: RosterState): number {
  const brigades = [...roster.brigadeInstances, ...(roster.allies ?? []).flatMap((a) => a.brigadeInstances)];
  return roster.commandItems.length + brigades.reduce((s, b) => s + brigadeLines(b).length, 0);
}

/** How many units a brigade holds, its commander not counted */
export function brigadeUnits(instance: RosterBrigadeInstance): number {
  return brigadeUnitLines(instance).reduce((s, { line }) => s + line.qty, 0);
}

/** How many units the army's brigades hold, its allies' included and its commanders not */
export function fightingUnits(roster: RosterState): number {
  const brigades = [...roster.brigadeInstances, ...(roster.allies ?? []).flatMap((a) => a.brigadeInstances)];
  return brigades.reduce((s, b) => s + brigadeUnits(b), 0);
}

export function unitsText(n: number): string {
  return `${n} ${n === 1 ? "unit" : "units"}`;
}

/**
 * The army's size as the lists show it: its points, or its units for a list whose book has no points (`Nation.noPoints`,
 * The Last Argument of Kings)
 */
export function armySizeText(nation: Nation, roster: RosterState): string {
  return nation.noPoints ? unitsText(fightingUnits(roster)) : `${rosterTotal(nation, roster)} pts`;
}

/** A cost as the builder shows it, e.g. "45 pts"; nothing for a list without points */
export function ptsText(nation: Nation, points: number): string {
  return nation.noPoints ? "" : `${points} pts`;
}
