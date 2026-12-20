import type { Metadata } from "next";
import { Suspense } from "react";
import { notFound } from "next/navigation";
import { ArmyBuilder } from "@/components/ArmyBuilder";
import { PreviewGate } from "@/components/PreviewGate";
import { getNation, getSupplement } from "@/data";
import { getRuleset } from "@/data/rulesets";
import { getBattle, getCampaign } from "@/data/battles";
import type { HistoricalForce } from "@/data/types";
import { battleImageUrl, forceHref } from "@/lib/forces";
import { pageMeta } from "@/lib/meta";

// A historical force's own page: the builder, with the force opened as a new list. It stays here, under its
// battle, until the list is first changed, when it's saved and moves to its army's page like any list.
// There are too many forces to build each page ahead of time, so they're made when first asked for.

type Params = { campaign: string; battle: string; force: string };

function find({ campaign, battle: battleId, force: forceId }: Params) {
  const battle = getBattle(campaign, battleId);
  const id = decodeURIComponent(forceId);
  const force: HistoricalForce | undefined = battle?.forces.find((f) => f.id === id);
  return battle && force ? { battle, force } : undefined;
}

export async function generateMetadata({ params }: { params: Promise<Params> }): Promise<Metadata> {
  const p = await params;
  const found = find(p);
  if (!found) return {};
  const { battle, force } = found;
  const campaign = getCampaign(battle.campaign);
  const nation = getNation(force.nationId);
  return pageMeta({
    title: `${force.name} at ${battle.name} · Historical forces`,
    description: `${force.name} as it fought at ${battle.name} (${battle.date})${campaign ? `, in ${campaign.name}` : ""}: a ${getRuleset(nation ? getSupplement(nation.supplementId)?.ruleset : undefined).name} force built from the ${nation?.name ?? ""} army list. ${force.summary}`,
    path: forceHref(battle, force),
    noindex: !!campaign?.preview,
    // Too many forces to draw each a card ahead of time, so each shares its battle's
    image: {
      url: battleImageUrl(battle),
      alt: `A painting of ${battle.name}, with each side's commander and flags`,
    },
  });
}

export default async function HistoricalForcePage({ params }: { params: Promise<Params> }) {
  const found = find(await params);
  if (!found) notFound();
  return (
    <PreviewGate preview={getCampaign(found.battle.campaign)?.preview}>
      <Suspense>
        <ArmyBuilder nationId={found.force.nationId} forceId={found.force.id} />
      </Suspense>
    </PreviewGate>
  );
}
