import type { Nation, UnitEntry } from "@/data/types";
import type { RosterState, RosterUnitLine } from "@/types/army";

export function unitCost(unit: UnitEntry, variantLabel?: string): number {
  if (unit.variants && unit.variants.length > 0) {
    const variant = unit.variants.find((v) => v.label === variantLabel) ?? unit.variants[0];
    return variant.cost;
  }
  return unit.cost ?? 0;
}

export function defaultVariantLabel(unit: UnitEntry): string | undefined {
  // The first the list's period allows, when it has one (a Union general of 1862 can't be Staff Rating 6)
  return unit.variants && unit.variants.length > 0
    ? (unit.variants.find((v) => !v.periodBlocked) ?? unit.variants[0]).label
    : undefined;
}

export function unitStatLine(unit: UnitEntry): string {
  const parts: string[] = [];
  if (unit.handToHand) parts.push(`H2H ${unit.handToHand}`);
  if (unit.shooting) parts.push(`Sh ${unit.shooting}`);
  if (unit.morale) parts.push(`Mo ${unit.morale}`);
  if (unit.stamina) parts.push(`St ${unit.stamina}`);
  return parts.join(" · ");
}

/**
 * A unit's priced choices for a Select. One from another campaign period is left out, unless it's the
 * one already chosen, which stays (and says why it doesn't fit) so the Select can still show it.
 */
export function variantSelectData(unit: UnitEntry, current?: string, noPoints?: boolean): { value: string; label: string }[] {
  return (unit.variants ?? [])
    .filter((v) => !v.periodBlocked || v.label === current)
    .map((v) => {
      // A list without points (`Nation.noPoints`) names each choice without a cost
      const notes = [noPoints ? "" : `${v.cost} pts`, v.periodBlocked ?? ""].filter(Boolean);
      return { value: v.label, label: notes.length ? `${v.label} (${notes.join(", ")})` : v.label };
    });
}

/**
 * A commander's name and rules as fielded: a famous general picked as one of a brigade general's Staff
 * Ratings (Custer as a Cavalry Brigade General) goes by his own name and rules, any other by the unit's
 */
export function commanderOf(unit: UnitEntry, variantLabel?: string): { name: string; special: string[]; named: boolean } {
  const variant = unit.variants?.find((v) => v.label === variantLabel);
  return variant?.name
    ? { name: variant.name, special: [...(unit.special ?? []), ...(variant.special ?? [])], named: true }
    : // A choice's own rules too, e.g. Hail Caesar's generic commander's Fighting Value
      { name: unit.name, special: [...(unit.special ?? []), ...(variant?.special ?? [])], named: false };
}

/** Why a commander can't be picked in the list's period: every one of his choices belongs to another, or null */
export function commanderPeriodBlocked(unit: UnitEntry): string | null {
  const variants = unit.variants ?? [];
  return variants.length > 0 && variants.every((v) => v.periodBlocked) ? (variants[0].periodBlocked ?? null) : null;
}

/** A commander's rating as fielded: his own, or the one he's picked at */
export function commanderRating(unit: UnitEntry, variantLabel?: string): number | undefined {
  if (unit.staffRating !== undefined) return unit.staffRating;
  return unit.variants?.find((v) => v.label === variantLabel)?.staffRating;
}

/**
 * A commander's rating in words for his row, e.g. "Command Rating 9" for a famous general, or the rating picked
 * when it says more ("Random Command Rating: 7 on a 1, 8 on 2-5, 9 on a 6"); undefined for one without a rating
 */
export function commanderRatingText(unit: UnitEntry, variantLabel: string | undefined, term: string): string | undefined {
  const variant = unit.variants?.find((v) => v.label === variantLabel);
  if (variant && !variant.famous && variant.label.includes(term)) return variant.label;
  const rating = commanderRating(unit, variantLabel);
  return rating === undefined ? undefined : `${term} ${rating}`;
}

/**
 * The real man a commander line is, when it's a famous general (Custer, Edward IV), who can lead only once in an
 * army: his own name, or for a named commander of the army's (Wellington) the unit's
 */
export function famousOf(unit: UnitEntry | undefined, variantLabel?: string): string | undefined {
  if (!unit) return undefined;
  const variant = unit.variants?.find((v) => v.label === variantLabel);
  if (variant?.name) return variant.who ?? variant.name;
  return unit.category === "Command" && unit.staffRating !== undefined ? unit.name : undefined;
}

/** Every commander line in the army, the army's own and each brigade's */
export function commanderLines(roster: RosterState): { line: RosterUnitLine; brigadeKey?: string }[] {
  return [
    ...roster.commandItems.map((line) => ({ line })),
    ...roster.brigadeInstances.flatMap((bi) => (bi.commanderLine ? [{ line: bi.commanderLine, brigadeKey: bi.key }] : [])),
  ];
}

/** The famous generals already leading somewhere in the army, other than on the line given */
export function famousInUse(nation: Nation, roster: RosterState, exceptLineKey?: string): Set<string> {
  return new Set(
    commanderLines(roster)
      .filter(({ line }) => line.key !== exceptLineKey)
      .map(({ line }) => famousOf(nation.units.find((u) => u.id === line.unitId), line.variantLabel))
      .filter((who): who is string => !!who)
  );
}
