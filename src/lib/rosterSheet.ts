import type { HistoricalArt, Nation } from "@/data/types";
import { alliesOf, allyRuleText } from "@/lib/allies";
import type { RosterState, RosterUnitLine } from "@/types/army";
import { getNation, getSupplement, termsFor } from "@/data";
import { capital, getRuleset, STANDS_STAT, type StatColumn, type StatKey } from "@/data/rulesets";
import { battleOf, getForce } from "@/data/battles";
import { commanderOf, commanderRating } from "@/lib/units";
import { armySizeText, brigadeTotal, brigadeUnits, lineTotal, rosterTotal } from "@/lib/points";
import { freeLines, resolveLine, type LineContext } from "@/lib/options";
import { periodText, rosterFlag, rosterPeriod } from "@/lib/periods";
import { attachedText, brigadeDisplayName, brigadeIssueText, validateRoster } from "@/lib/validate";
import { armyPortrait, commanderPortrait } from "@/lib/portraits";

/**
 * The roster as a sheet to read, print or save as a PDF: everything worked out once, so the view in the builder
 * and the PDF show the very same list.
 */
export interface RosterSheet {
  title: string;
  /** Nation, book and period, e.g. ["Union, Western Theatre", "Glory Hallelujah!", "1862"] */
  subtitle: string[];
  /** Set for a list from a community (fan-made) supplement, credited to its author, so the sheet says it isn't official */
  community?: { author?: string };
  points: number;
  /** The list has no points (`Nation.noPoints`): the sheet shows no costs, and the army's size in units */
  noPoints?: boolean;
  /** The army's size as shown: "1,250 pts", or for a list without points "14 units" */
  size: string;
  flag?: string;
  /** The army commander's portrait (a named general's, or the historical force's) */
  portrait?: HistoricalArt;
  /** The historical force the list was started from, and where it fought */
  origin?: { battle: string; date: string; force: string; formation?: string; summary: string };
  command: SheetCommander[];
  /** The command card's title, e.g. "Army command" (Pike & Shotte's "Overall command") */
  commandTitle: string;
  /** What a commander's rating is called, in two words for the badge: ["Staff", "Rating"] or ["Command", "Rating"] */
  ratingWords: [string, string];
  /** The unit stats to show, as the rule set's books give them (Hail Caesar's six, Black Powder's four) */
  stats: StatColumn[];
  /** "brigade" and "brigades", or Pike & Shotte's "battalia", for the count of them */
  brigadeWords: [string, string];
  /** How many brigades the army has, its allies' among them */
  brigadeCount: number;
  commandPoints: number;
  brigades: SheetBrigade[];
  /** The army's allied contingents, each another list's brigades */
  allyContingents: { key: string; name: string; flag?: string; points: number; brigades: SheetBrigade[] }[];
  /** What's out of the ordinary, the whole army's */
  issues: { errors: string[]; todos: string[]; historical: string[] };
  specialRules: string[];
  allies: string[];
  notes: string[];
}

export interface SheetCommander {
  /** His own name where he has one, e.g. "Maj-Gen John A. McClernand", else his post */
  name: string;
  /** His post, when the name above is his own: "Commanding General" */
  post?: string;
  staffRating?: number;
  special: string[];
  points: number;
  portrait?: HistoricalArt;
  /**
   * For a general who leads a division of his own (the Wars of the Roses'), shown in the army's command too:
   * that division's name, where his points are counted
   */
  leads?: string;
}

export interface SheetUnit {
  /** The player's name for it, e.g. "8th Illinois", else what it is */
  name: string;
  /** What it is, when the name above is the player's own: "Smoothbore Musket Infantry (Stamina 2)" */
  kind?: string;
  /** Its regiment's own flag, from the historical force it was started from */
  flag?: string;
  qty: number;
  /** Infantry, Cavalry, Artillery… */
  type: string;
  stats: Partial<Record<StatKey, string>>;
  special: string[];
  points: number | "free";
  /** "attached to 2nd Infantry Brigade", for an army battery */
  attached?: string;
}

export interface SheetBrigade {
  key: string;
  /** The player's name for it, else its type */
  name: string;
  /** Its type, when the name above is the player's own */
  type?: string;
  points: number;
  /** How many units it holds, its commander not counted */
  units: number;
  commander?: SheetCommander;
  /** Where it breaks the list's rules just as the historical force did ("As it fought") */
  historical: string[];
  /** Its regiments, each under its own label, then the units outside them: under their slot's label beside
   *  regiments, else in one unlabelled list */
  groups: { label?: string; units: SheetUnit[] }[];
}


function commander(nation: Nation, line: RosterUnitLine): SheetCommander | undefined {
  const unit = nation.units.find((u) => u.id === line.unitId);
  if (!unit) return undefined;
  const who = commanderOf(unit, line.variantLabel);
  const own = line.name?.trim();
  return {
    // The player's (or the force's) name for him, else a famous general's own (Custer), with his post after it
    name: own || who.name,
    post: own ? who.name : who.named ? unit.name : undefined,
    staffRating: commanderRating(unit, line.variantLabel),
    special: who.special,
    points: lineTotal(nation, line),
    portrait: commanderPortrait(line, unit, nation.id),
  };
}

function unitOf(nation: Nation, roster: RosterState, line: RosterUnitLine, ctx: LineContext): SheetUnit | undefined {
  const resolved = resolveLine(nation, line, ctx);
  if (!resolved) return undefined;
  const own = line.name?.trim();
  const cost = lineTotal(nation, line, ctx);
  return {
    name: own || resolved.name,
    kind: own ? resolved.name : undefined,
    flag: line.flag,
    qty: line.qty,
    type: resolved.unit.type,
    // Stats as upgraded, e.g. a veteran Dragoon's Hand-to-Hand 9
    stats: {
      handToHand: resolved.handToHand,
      shooting: resolved.shooting,
      clash: resolved.clash,
      sustained: resolved.sustained,
      shortRange: resolved.shortRange,
      longRange: resolved.longRange,
      morale: resolved.morale,
      stamina: resolved.stamina,
      stands: resolved.stands?.toString(),
    },
    special: resolved.special,
    points: ctx.free?.has(line.key) && cost === 0 ? "free" : cost,
    attached: attachedText(nation, roster, line.attachedTo) ?? undefined,
  };
}

/** A roster's brigades as the sheet shows them: the army's own, or an allied contingent's */
function sheetBrigades(
  nation: Nation,
  roster: RosterState,
  issues: ReturnType<typeof validateRoster>,
  free: ReturnType<typeof freeLines>
): SheetBrigade[] {
  const brigades: SheetBrigade[] = [];
  for (const instance of roster.brigadeInstances) {
    const bt = nation.brigades.find((b) => b.id === instance.brigadeTypeId);
    if (!bt) continue;
    const groups: SheetBrigade["groups"] = [];
    bt.slots.forEach((slot, slotIdx) => {
      if (!slot.regiment) return;
      (instance.regimentSlots?.[slotIdx] ?? []).forEach((reg, regIdx) => {
        const units = reg.slotLines
          .flat()
          .map((line) => unitOf(nation, roster, line, { bt, regimentOptions: reg.options, free }))
          .filter((u): u is SheetUnit => !!u);
        if (units.length === 0) return;
        const label = `${slot.regiment!.label} #${regIdx + 1}`;
        const tags = (bt.options ?? []).filter((o) => reg.options?.includes(o.id)).map((o) => o.label);
        groups.push({
          label: [reg.name?.trim() ? `${reg.name.trim()} · ${label}` : label, ...tags].join(" · "),
          units,
        });
      });
    });
    // Units outside any regiment. Beside regiments they go in blocks of their own under their slot's name
    // ("Attached Batteries"), so a lone battery isn't left trailing; in a brigade of plain slots, one list.
    const unitsIn = (lines: RosterUnitLine[]) =>
      lines.map((line) => unitOf(nation, roster, line, { bt, free })).filter((u): u is SheetUnit => !!u);
    if (groups.length > 0) {
      instance.slotLines.forEach((lines, slotIdx) => {
        const units = unitsIn(lines ?? []);
        // Its name without the builder's note on when it may be taken: "Foot Artillery Battery (optional, …)"
        const label = bt.slots[slotIdx]?.label.replace(/\s*\(.*\)\s*$/, "");
        if (units.length > 0) groups.push({ label, units });
      });
    } else {
      const units = unitsIn(instance.slotLines.flat());
      if (units.length > 0) groups.push({ units });
    }

    const own = instance.name?.trim();
    // The general, where he leads a division of his own, is named as such over his post there
    const general = nation.generalLeadsBrigade && !roster.asAlly && instance.key === roster.generalBrigadeKey;
    const lead = instance.commanderLine ? commander(nation, instance.commanderLine) : undefined;
    if (lead && general) lead.post = [capital(termsFor(nation).armyCommander), lead.post].filter(Boolean).join(" · ");
    brigades.push({
      key: instance.key,
      name: own || bt.name,
      type: own ? bt.name : undefined,
      points: brigadeTotal(nation, instance, free),
      units: brigadeUnits(instance),
      commander: lead,
      historical: issues
        .filter((i) => i.level === "historical" && i.brigadeKey === instance.key)
        .map((i) => brigadeIssueText(i.message, bt.name)),
      groups,
    });
  }
  return brigades;
}

export function rosterSheet(nation: Nation, roster: RosterState): RosterSheet {
  const free = freeLines(nation, roster);
  const period = rosterPeriod(nation, roster);
  const supplement = getSupplement(nation.supplementId);
  const force = roster.sourceForceId ? getForce(roster.sourceForceId) : undefined;
  const battle = roster.sourceForceId ? battleOf(roster.sourceForceId) : undefined;

  const command = roster.commandItems
    .map((line) => commander(nation, line))
    .filter((c): c is SheetCommander => !!c);

  const issues = validateRoster(nation, roster);
  const brigades = sheetBrigades(nation, roster, issues, free);

  // A general who leads a division of his own is still the army's general: he heads the command card as in other
  // lists, with his points left in his division
  const generalKey = nation.generalLeadsBrigade ? roster.generalBrigadeKey : undefined;
  const generalLine = roster.brigadeInstances.find((bi) => bi.key === generalKey)?.commanderLine;
  const generalOf = generalLine && commander(nation, generalLine);
  if (generalKey && generalOf) {
    // His rules are given once, on his division's card
    command.unshift({
      ...generalOf,
      post: capital(termsFor(nation).armyCommander),
      special: [],
      leads: brigadeDisplayName(nation, roster, generalKey),
    });
  }

  // A brigade's issue reads with its brigade's name in front, as it would away from its card. Its historical
  // departures are on its own card too, as the builder's "As it fought".
  const said = (level: "error" | "todo" | "historical") =>
    issues
      .filter((i) => i.level === level)
      .map((i) => {
        if (!i.brigadeKey) return i.message;
        const type =
          nation.brigades.find(
            (b) => b.id === roster.brigadeInstances.find((bi) => bi.key === i.brigadeKey)?.brigadeTypeId
          )?.name ?? "";
        return `${brigadeDisplayName(nation, roster, i.brigadeKey)}: ${brigadeIssueText(i.message, type)}`;
      });

  const terms = termsFor(nation);
  const [ratingFirst, ...ratingRest] = terms.rating.split(" ");
  return {
    title: roster.armyName.trim() || nation.name,
    commandTitle: `${capital(terms.armyCommander.split(" ")[0])} command`,
    ratingWords: [ratingFirst, ratingRest.join(" ")],
    brigadeWords: [terms.brigade, terms.brigades],
    brigadeCount: roster.brigadeInstances.length + alliesOf(roster).reduce((n, a) => n + a.roster.brigadeInstances.length, 0),
    // An Epic Battles book's units say how many stands they are, after the rule set's stats
    stats: [...getRuleset(supplement?.ruleset).stats, ...(supplement?.epic ? [STANDS_STAT] : [])],
    subtitle: [nation.name, supplement?.name, period ? periodText(period) : undefined].filter(
      (s): s is string => !!s
    ),
    community: supplement?.community ? { author: nation.attribution?.author ?? supplement.author } : undefined,
    points: rosterTotal(nation, roster),
    noPoints: nation.noPoints || undefined,
    size: armySizeText(nation, roster),
    flag: rosterFlag(nation, roster),
    portrait: armyPortrait(roster, nation),
    origin:
      force && battle
        ? { battle: battle.name, date: battle.date, force: force.name, formation: force.formation, summary: force.summary }
        : undefined,
    command,
    commandPoints: command.filter((c) => !c.leads).reduce((sum, c) => sum + c.points, 0),
    brigades,
    allyContingents: alliesOf(roster).map(({ contingent, nation: ally, roster: own }) => {
      const base = getNation(contingent.nationId);
      return {
        key: contingent.key,
        name: `${base?.name ?? ally.name} allies`,
        flag: base ? rosterFlag(base, own) : undefined,
        points: rosterTotal(ally, own),
        brigades: sheetBrigades(ally, own, validateRoster(ally, own), freeLines(ally, own)),
      };
    }),
    issues: { errors: said("error"), todos: said("todo"), historical: said("historical") },
    specialRules: nation.specialRules ?? [],
    allies: (nation.alliesRules ?? []).map(allyRuleText),
    notes: nation.notes,
  };
}
