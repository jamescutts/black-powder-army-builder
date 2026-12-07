// The Historical forces pages' sharing images (app/forces): each campaign's and battle's painting, with its
// commanders' portraits and the flags they fought under. A force's page has too many siblings to draw each ahead
// of time, so it shares its battle's (lib/forces.ts battleImageUrl).

import { getNation } from "@/data";
import { battles, battlesIn, campaigns, eras, getBattle, getCampaign } from "@/data/battles";
import type { HistoricalBattle, HistoricalCampaign } from "@/data/types";
import { artCard, drawable, previewCard, type Art, type CardCommander } from "@/lib/og";

const plural = (n: number, one: string, many: string) => `${n.toLocaleString("en-GB")} ${n === 1 ? one : many}`;

/** The first painting the card can draw: one of the WebP paintings can't be, so the next is used */
const firstDrawable = (...arts: (Art | undefined)[]) => arts.find(drawable);

/** A campaign's painting, else the first of its battles' */
const campaignArt = (c: HistoricalCampaign) => firstDrawable(c.art, ...battlesIn(c.id).map((b) => b.art));

/** The flags each side of a battle fought under, by side, in the order its forces give them */
function sideFlags(battle: HistoricalBattle): Map<string, string[]> {
  const flags = new Map<string, string[]>();
  const add = (side: string, flag: string | undefined) => {
    if (!flag) return;
    const list = flags.get(side) ?? [];
    if (!list.includes(flag)) list.push(flag);
    flags.set(side, list);
  };
  for (const f of battle.forces) {
    const nation = getNation(f.nationId);
    add(f.side, f.flag ?? nation?.flagFiles?.[0] ?? nation?.flagFile);
  }
  for (const f of battle.toCome ?? []) add(f.side, f.flag);
  return flags;
}

/** What a battle's page shows: its painting, its date and forces, and each side's commander under his flags */
export function battleImage(campaignId: string, battleId: string) {
  const campaign = getCampaign(campaignId);
  const battle = getBattle(campaignId, battleId);
  if (!campaign || !battle || campaign.preview) return previewCard();
  const flags = sideFlags(battle);
  // Sides in the order their forces come, then any with a commander but no force yet
  const sideNames = [...new Set([...flags.keys(), ...Object.keys(battle.sides ?? {})])];
  const commanders: CardCommander[] = battle.sides
    ? sideNames.flatMap((side) => {
        const s = battle.sides![side];
        return s ? [{ name: s.commander, portrait: s.portrait, flags: flags.get(side) }] : [];
      })
    : [];
  const forces = battle.forces.length;
  return artCard({
    art: firstDrawable(battle.art, campaign.art),
    kicker: campaign.name,
    title: battle.name,
    subtitle: `${battle.date} · ${forces > 0 ? plural(forces, "force", "forces") : "forces to come"}`,
    commanders,
    flags: commanders.length ? [] : [...flags.values()].flat(),
  });
}

/** A campaign's: its painting, dates and battles, and its chief commanders (else each side's flags) */
export function campaignImage(campaignId: string) {
  const campaign = getCampaign(campaignId);
  if (!campaign || campaign.preview) return previewCard();
  const fought = battlesIn(campaign.id);
  const forces = fought.reduce((n, b) => n + b.forces.length, 0);
  const commanders = (campaign.commanders ?? []).filter((c) => c.portrait).slice(0, 3);
  return artCard({
    art: campaignArt(campaign),
    kicker: `Historical forces · ${campaign.dates}`,
    title: campaign.name,
    subtitle: `${plural(fought.length, "battle", "battles")} · ${plural(forces, "force", "forces")}`,
    commanders: commanders.map((c) => ({ name: c.name, portrait: c.portrait })),
    flags: commanders.length ? [] : (campaign.sides ?? []).flatMap((s) => s.flags.flatMap((f) => (f.src ? [f.src] : []))),
  });
}

// Generals from across the eras for the Historical forces page's card, by campaign (the first of each's commanders)
const FAMOUS = ["peninsular-war", "hundred-days", "american-civil-war"];

/** The Historical forces page's: Waterloo's painting, its span and totals, and a general from each age */
export function forcesImage() {
  const waterloo = getBattle("hundred-days", "waterloo");
  const forces = battles.reduce((n, b) => n + b.forces.length, 0);
  const years = eras.map((e) => e.years);
  const span = `${years[0].split("–")[0]}–${years[years.length - 1].split("–").pop()}`;
  const commanders = FAMOUS.flatMap((id) => {
    const c = campaigns.find((c) => c.id === id)?.commanders?.find((c) => c.portrait);
    return c ? [{ name: c.name, portrait: c.portrait }] : [];
  });
  return artCard({
    art: firstDrawable(waterloo?.art, ...campaigns.map(campaignArt)),
    kicker: `Orders of battle · ${span}`,
    title: "Historical forces",
    subtitle: `${plural(battles.length, "battle", "battles")} · ${plural(forces, "force", "forces")}`,
    commanders,
  });
}
