import type { AlliesRule, Nation } from "@/data/types";
import type { RosterAllyContingent, RosterState } from "@/types/army";
import { getNation, nations } from "@/data";
import { nationForPeriod } from "@/lib/periods";

/**
 * Allied contingents: brigades from another army list, in the army of one whose book allows them. Each is kept
 * as the ally list's own brigades and checked against that list's rules, as if a small army of its own, with
 * the main list's `alliesRules` deciding which lists may join and how much of the army they may be.
 */

/** The rule a list joins under: the first naming it, else the first open to any list (unless it must be named) */
export function allyRuleFor(nation: Nation, allyId: string): AlliesRule | undefined {
  const rules = nation.alliesRules ?? [];
  const named = rules.find((r) => r.nationIds?.includes(allyId));
  if (named || getNation(allyId)?.allyOnlyWhenNamed) return named;
  return rules.find((r) => !r.nationIds?.length);
}

/**
 * The lists the army may take allies from: those its rules name, and, where a rule is open to any list ("any one
 * allied list"), every other list of the same book but those that join only where named (an enemy list)
 */
export function allyChoices(nation: Nation): Nation[] {
  const rules = nation.alliesRules ?? [];
  const named = new Set(rules.flatMap((r) => r.nationIds ?? []));
  const open = rules.some((r) => !r.nationIds?.length);
  return nations.filter(
    (n) => n.id !== nation.id && (named.has(n.id) || (open && n.supplementId === nation.supplementId && !n.allyOnlyWhenNamed))
  );
}

/** The ally's list, as its period has it */
export function allyNation(contingent: RosterAllyContingent): Nation | undefined {
  const n = getNation(contingent.nationId);
  return n && nationForPeriod(n, contingent.period);
}

/** A contingent seen as a roster of its own, to build, price and check with its own list */
export function allyRoster(contingent: RosterAllyContingent): RosterState {
  return {
    nationId: contingent.nationId,
    armyName: "",
    period: contingent.period,
    commandItems: [],
    brigadeInstances: contingent.brigadeInstances,
    // Its first division is its leader's, for what only the general's division may take (the Welsh Teulu)
    generalBrigadeKey: contingent.brigadeInstances[0]?.key,
    asAlly: true,
  };
}

/** Every contingent with its list, leaving out any whose list has gone */
export function alliesOf(roster: RosterState): { contingent: RosterAllyContingent; nation: Nation; roster: RosterState }[] {
  return (roster.allies ?? []).flatMap((contingent) => {
    const nation = allyNation(contingent);
    return nation ? [{ contingent, nation, roster: allyRoster(contingent) }] : [];
  });
}

/** The rule in words: "Up to half of the divisions from Welsh or Saxons." */
export function allyRuleText(rule: AlliesRule): string {
  const names = (rule.nationIds ?? [])
    .map((id) => getNation(id)?.name)
    .filter((name): name is string => name !== undefined);
  const source = names.length > 0 ? names.join(" or ") : rule.note;
  const extra = names.length > 0 && rule.note ? ` (${rule.note})` : "";
  const share = rule.byDivisions
    ? `${rule.maxPercent === 50 ? "half" : `${rule.maxPercent}%`} of the divisions`
    : `${rule.maxPercent}% of points`;
  return `Up to ${share} from ${source}${extra}.`;
}
