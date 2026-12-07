import type { BrigadeType, BrigadeSlot, CommandRule, Nation } from "@/data/types";
import type { RosterBrigadeInstance, RosterState, RosterUnitLine } from "@/types/army";

export function countByType(instances: RosterBrigadeInstance[], brigadeTypeId: string): number {
  return instances.filter((bi) => bi.brigadeTypeId === brigadeTypeId).length;
}

function countByTypes(instances: RosterBrigadeInstance[], brigadeTypeIds: string[]): number {
  return brigadeTypeIds.reduce((sum, id) => sum + countByType(instances, id), 0);
}

/** The effective maximum for this brigade type given how many of its ratio-linked brigade types are in the army. */
export function effectiveMax(bt: BrigadeType, instances: RosterBrigadeInstance[]): number {
  if (!bt.maxRatio) return bt.max;
  const { brigadeTypeIds, onlyWithout } = bt.maxRatio;
  const linkedCount = instances.filter(
    (bi) => brigadeTypeIds.includes(bi.brigadeTypeId) && !(onlyWithout && countUnitsInInstance(bi, onlyWithout) > 0)
  ).length;
  const ratioMax = Math.floor(linkedCount / bt.maxRatio.ratio);
  return Math.min(bt.max, ratioMax);
}

/** A brigade type's prerequisites as a list: `requires` may be one or several, all of which must be met */
export function requirementsOf(bt: BrigadeType): { brigadeTypeIds: string[]; min: number }[] {
  if (!bt.requires) return [];
  return Array.isArray(bt.requires) ? bt.requires : [bt.requires];
}

/** Whether this brigade type's `requires` preconditions (if any) are all currently met. */
export function requirementMet(bt: BrigadeType, instances: RosterBrigadeInstance[]): boolean {
  return requirementsOf(bt).every((r) => countByTypes(instances, r.brigadeTypeIds) >= r.min);
}

export function requirementLabel(bt: BrigadeType, nationBrigades: BrigadeType[]): string | null {
  const parts = requirementsOf(bt).map((r) => {
    const names = r.brigadeTypeIds.map((id) => nationBrigades.find((b) => b.id === id)?.name ?? id);
    return `at least ${r.min} × ${names.join("/")}`;
  });
  return parts.length ? `Requires ${parts.join(" and ")}` : null;
}

/**
 * How many battalions a brigade counts toward its `maxBattalions`: every unit in the counted slots, each
 * as one unless the rule weighs it otherwise (a Spanish Light half-battalion counts as half).
 */
export function battalionCount(bt: BrigadeType, instance: RosterBrigadeInstance): number {
  const cap = bt.maxBattalions;
  if (!cap) return 0;
  const indices = cap.countSlotIndices ?? bt.slots.map((_, i) => i);
  if (!cap.weights) return indices.reduce((s, i) => s + slotUnitCount(instance, i), 0);
  return indices.reduce(
    (s, i) =>
      s +
      [
        ...(instance.slotLines[i] ?? []),
        ...(instance.regimentSlots?.[i] ?? []).flatMap((reg) => reg.slotLines.flat()),
      ].reduce((n, l) => n + l.qty * (cap.weights?.[l.unitId] ?? 1), 0),
    0
  );
}

/**
 * The share of a brigade's regiments outside its largest class, when a brigade type limits mixing
 * (France's Peninsular cavalry: Dragoons or light cavalry, with up to one of the other)
 */
export function mixedOthers(bt: BrigadeType, instance: RosterBrigadeInstance, extraUnitId?: string): number {
  const mix = bt.mixLimit;
  if (!mix) return 0;
  const counts = mix.groups.map(
    (g) => countUnitsInInstance(instance, g.unitIds) + (extraUnitId && g.unitIds.includes(extraUnitId) ? 1 : 0)
  );
  return counts.reduce((a, b) => a + b, 0) - Math.max(0, ...counts);
}

// ─── Per-unit conditional cap helpers ────────────────────────────────────────

type UnitCap = NonNullable<BrigadeSlot["unitCaps"]>[number];

/**
 * Whether the prerequisite for a unit cap is satisfied.
 * Returns true if the cap has no `requiresBrigades` condition, or if the condition is met.
 */
export function unitCapRequirementMet(cap: UnitCap, instances: RosterBrigadeInstance[]): boolean {
  if (!cap.requiresBrigades) return true;
  return countByTypes(instances, cap.requiresBrigades.brigadeTypeIds) >= cap.requiresBrigades.min;
}

/**
 * Compute the effective army-wide maximum for a unit cap, taking into account its `maxRatio`
 * scaling (if any). Without maxRatio the base `armyMax` is returned unchanged.
 */
export function effectiveUnitCapMax(cap: UnitCap, instances: RosterBrigadeInstance[]): number {
  if (!cap.maxRatio) return cap.armyMax;
  const linkedCount = countByTypes(instances, cap.maxRatio.brigadeTypeIds);
  const ratioMax = Math.floor(linkedCount / cap.maxRatio.ratio);
  return Math.min(cap.armyMax, ratioMax);
}

// ─── Brigade-level unit count prerequisite (requiresBrigadeCount) ────────────

/**
 * Count total unit qty for a given slot index in a brigade instance.
 * Handles both flat slots (slotLines) and regiment slots (regimentSlots).
 */
export function slotUnitCount(instance: RosterBrigadeInstance, slotIndex: number): number {
  // Check regiment slots first
  const regiments = instance.regimentSlots?.[slotIndex];
  if (regiments && regiments.length > 0) {
    return regiments.reduce((sum, reg) =>
      sum + reg.slotLines.reduce((rSum, lines) =>
        rSum + lines.reduce((lSum, l) => lSum + l.qty, 0), 0), 0);
  }
  // Fall back to flat slot lines
  const lines = instance.slotLines[slotIndex] ?? [];
  return lines.reduce((s, l) => s + l.qty, 0);
}

/**
 * Count the total qty of the specified unit ids within a single brigade instance
 * (every slot, flat and regiment sub-slots).
 */
export function countUnitsInInstance(instance: RosterBrigadeInstance, unitIds: string[]): number {
  const idSet = new Set(unitIds);
  let total = 0;
  // Flat slots
  for (const lines of instance.slotLines) {
    for (const line of lines) {
      if (idSet.has(line.unitId)) total += line.qty;
    }
  }
  // Regiment slots
  for (const regSlot of instance.regimentSlots ?? []) {
    if (!regSlot) continue;
    for (const reg of regSlot) {
      for (const lines of reg.slotLines) {
        for (const line of lines) {
          if (idSet.has(line.unitId)) total += line.qty;
        }
      }
    }
  }
  return total;
}

/**
 * Whether a slot's `requiresBrigadeCount` condition is met for a given brigade instance.
 * Counts the qty of the listed unit ids within this brigade instance (all slots, flat and
 * regiment sub-slots) and checks it against the minimum, and the maximum where there is one.
 */
export function brigadeCountRequirementMet(
  slot: BrigadeSlot,
  instance: RosterBrigadeInstance
): boolean {
  if (!slot.requiresBrigadeCount) return true;
  const { unitIds, min, max } = slot.requiresBrigadeCount;
  const total = countUnitsInInstance(instance, unitIds);
  return total >= min && (max === undefined || total <= max);
}

// ─── Rules that turn on the army commander's choices (the Ottoman Sultan) ────────

/** What the army commander's choices bring, as tags on their variants (the Sultan → "sultan") */
export function commandTags(nation: Nation, roster: RosterState): Set<string> {
  const tags = new Set<string>();
  for (const line of roster.commandItems) {
    const variant = nation.units.find((u) => u.id === line.unitId)?.variants?.find((v) => v.label === line.variantLabel);
    for (const tag of variant?.tags ?? []) tags.add(tag);
  }
  return tags;
}

/** The list's command rules that hold for the army as it stands */
export function commandRulesInForce(nation: Nation, roster: RosterState): CommandRule[] {
  if (!nation.commandRules?.length) return [];
  const tags = commandTags(nation, roster);
  return nation.commandRules.filter((r) => tags.has(r.tag) === r.when);
}

/** The command rule in force that keeps a brigade type out of the army, if any */
export function brigadeCommandRule(nation: Nation, roster: RosterState, brigadeTypeId: string): CommandRule | undefined {
  return commandRulesInForce(nation, roster).find((r) => r.brigadeTypeIds?.includes(brigadeTypeId));
}

/** The command rule in force that keeps a slot empty, if any */
export function slotCommandRule(
  nation: Nation,
  roster: RosterState,
  brigadeTypeId: string,
  slotIndex: number
): CommandRule | undefined {
  return commandRulesInForce(nation, roster).find((r) =>
    r.slots?.some((s) => s.brigadeTypeId === brigadeTypeId && s.slotIndex === slotIndex)
  );
}

/** The command rule in force a brigade type needs other brigades for, if it doesn't have them yet */
export function unmetCommandRequirement(
  nation: Nation,
  roster: RosterState,
  brigadeTypeId: string
): CommandRule | undefined {
  return commandRulesInForce(nation, roster).find(
    (r) =>
      r.requires?.brigadeTypeId === brigadeTypeId &&
      countByTypes(roster.brigadeInstances, r.requires.brigadeTypeIds) < r.requires.min
  );
}

/** The brigades holding any of these units */
export function brigadesHoldingUnits(instances: RosterBrigadeInstance[], unitIds: string[]): RosterBrigadeInstance[] {
  return instances.filter((bi) => countUnitsInInstance(bi, unitIds) > 0);
}

// ─── Army-wide unit count requirement ────────────────────────────────────────

/**
 * Count the total qty of specified unit ids across the entire army (all brigade instances,
 * flat slots and regiment sub-slots).
 */
export function countUnitsInArmy(instances: RosterBrigadeInstance[], unitIds: string[]): number {
  const idSet = new Set(unitIds);
  let total = 0;
  for (const bi of instances) {
    // Its commander, for a limit counted by commanders, e.g. Hail Caesar's "one gun per division"
    if (bi.commanderLine && idSet.has(bi.commanderLine.unitId)) total += 1;
    // Flat slots
    for (const lines of bi.slotLines) {
      for (const line of lines) {
        if (idSet.has(line.unitId)) total += line.qty;
      }
    }
    // Regiment slots
    for (const regSlot of bi.regimentSlots ?? []) {
      if (!regSlot) continue;
      for (const reg of regSlot) {
        for (const lines of reg.slotLines) {
          for (const line of lines) {
            if (idSet.has(line.unitId)) total += line.qty;
          }
        }
      }
    }
  }
  return total;
}

/**
 * The units a `unitRatioCaps` rule caps, as `countUnitsInArmy` counts them, but with a line carrying one of
 * `halfOptionIds` (a half battery) counted as half, e.g. the Dutch horse battery "split into two half batteries"
 */
export function countCappedUnits(instances: RosterBrigadeInstance[], unitIds: string[], halfOptionIds?: string[]): number {
  const full = countUnitsInArmy(instances, unitIds);
  if (!halfOptionIds?.length) return full;
  const idSet = new Set(unitIds);
  let halves = 0;
  for (const bi of instances) {
    for (const lines of bi.slotLines) {
      for (const line of lines) {
        if (idSet.has(line.unitId) && line.options?.some((o) => halfOptionIds.includes(o))) halves += line.qty;
      }
    }
  }
  return full - halves / 2;
}

/**
 * Whether a slot's `requiresArmyUnitCount` condition is met.
 */
export function armyUnitCountRequirementMet(
  slot: BrigadeSlot,
  instances: RosterBrigadeInstance[]
): boolean {
  if (!slot.requiresArmyUnitCount) return true;
  const count = countUnitsInArmy(instances, slot.requiresArmyUnitCount.unitIds);
  return count >= slot.requiresArmyUnitCount.min;
}

// ─── Effective per-slot max for the UI badge (dynamic caps) ──────────────────

/**
 * Compute the effective max qty for a flat slot given its current lines and the brigade instance.
 * Considers static `max`, per-unit `unitLimits`, and `dynamicUnitLimits` (regimental artillery
 * ratios). Because dynamic slots use `singleUnitType`, the effective max is the cap that applies
 * to whichever unit type is currently in the slot (falling back to the static max when empty).
 */
export function effectiveSlotMax(
  slot: BrigadeSlot,
  lines: RosterUnitLine[],
  instance: RosterBrigadeInstance
): number {
  // Determine which unit ids are currently present
  const presentIds = [...new Set(lines.filter((l) => l.qty > 0).map((l) => l.unitId))];

  const capForUnit = (unitId: string): number => {
    // dynamicUnitLimits take priority
    const dyn = slot.dynamicUnitLimits?.find((d) => d.unitId === unitId);
    if (dyn) {
      if (dyn.perBattalions) {
        const battalions = dyn.perBattalions.countSlotIndices.reduce(
          (sum, idx) => sum + slotUnitCount(instance, idx), 0
        );
        return Math.floor(battalions / dyn.perBattalions.ratio);
      }
      if (dyn.perQualifyingRegiment) {
        const { regimentSlotIndices, minBattalions } = dyn.perQualifyingRegiment;
        let qualifying = 0;
        for (const idx of regimentSlotIndices) {
          for (const reg of instance.regimentSlots?.[idx] ?? []) {
            const bn = reg.slotLines.reduce((s, ls) => s + ls.reduce((a, l) => a + l.qty, 0), 0);
            if (bn >= minBattalions) qualifying += 1;
          }
        }
        return qualifying;
      }
    }
    const lim = slot.unitLimits?.find((u) => u.unitId === unitId);
    if (lim) return lim.max;
    return slot.max;
  };

  if (presentIds.length === 0) {
    // Nothing picked yet: a slot whose units scale with the brigade (regimental artillery "1 per 2
    // battalions") allows as many as its most generous unit would, which is none until there are
    // battalions to support it. Other slots offer their static max.
    if (slot.dynamicUnitLimits?.length) return Math.min(slot.max, Math.max(...slot.unitIds.map(capForUnit)));
    return slot.max;
  }
  // For singleUnitType slots (one present id) or slots with dynamic ratios, the effective max is
  // the cap that applies to whichever unit type is present. For ordinary mixed slots, per-unit
  // `unitLimits` cap individual units but do NOT reduce the slot's overall capacity, so the
  // effective total max is the static slot max.
  const usesDynamicOrSingle = slot.singleUnitType || (slot.dynamicUnitLimits?.length ?? 0) > 0;
  if (!usesDynamicOrSingle) {
    return slot.max;
  }
  return Math.max(...presentIds.map(capForUnit));
}

// ─── Rules counted across a brigade's slots or the army's regiments ──────────

/** Whether a choice in a brigade's `maxChoices` rule has been taken */
export function choiceTaken(instance: RosterBrigadeInstance, choice: { slotIndex: number; unitIds?: string[] }): boolean {
  const regiments = instance.regimentSlots?.[choice.slotIndex];
  if (regiments && regiments.length > 0) return true;
  return (instance.slotLines[choice.slotIndex] ?? []).some((l) => !choice.unitIds || choice.unitIds.includes(l.unitId));
}

/** How many of a brigade's `maxChoices` are taken */
export function choicesTaken(bt: BrigadeType, instance: RosterBrigadeInstance): number {
  return (bt.maxChoices?.choices ?? []).filter((c) => choiceTaken(instance, c)).length;
}

/** How many regiments in the army hold any of these units */
export function regimentsHolding(instances: RosterBrigadeInstance[], unitIds: string[]): number {
  return instances.reduce(
    (n, bi) =>
      n +
      (bi.regimentSlots ?? []).reduce(
        (m, slot) => m + (slot ?? []).filter((reg) => reg.slotLines.flat().some((l) => unitIds.includes(l.unitId))).length,
        0
      ),
    0
  );
}
