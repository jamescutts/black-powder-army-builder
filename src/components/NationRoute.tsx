"use client";

import { Suspense, useEffect } from "react";
import { useParams, useRouter, useSearchParams } from "next/navigation";
import { getNation, getSupplement, previewOf, rulesetIdOf, supplementHref } from "@/data";
import { getRuleset } from "@/data/rulesets";
import { battleOf, getForce } from "@/data/battles";
import { forceHref } from "@/lib/forces";
import { ArmyBuilder } from "@/components/ArmyBuilder";
import { PreviewGate } from "@/components/PreviewGate";

/**
 * A rule set's army list page, e.g. /black-powder/[supplement]/[nation]: the builder, once the address is checked.
 * An army list under the wrong book or rule set is sent on to its supplement's page, or the rule set's.
 */
export function NationRoute({ rulesetId }: { rulesetId: string }) {
  const params = useParams<{ supplement: string; nation: string }>();
  const router = useRouter();

  const nation = getNation(params.nation);
  const supplement = nation ? getSupplement(nation.supplementId) : undefined;
  const nationValid =
    !!nation && !!supplement && nation.supplementId === params.supplement && rulesetIdOf(supplement) === rulesetId;

  useEffect(() => {
    if (!nationValid) router.replace(supplement ? supplementHref(supplement) : getRuleset(rulesetId).href);
  }, [nationValid, supplement, rulesetId, router]);

  if (!nationValid) return null;

  // Reads which saved list to open from the address (?list=...)
  return (
    <PreviewGate preview={previewOf(nation.supplementId)} rulesetId={rulesetId}>
      <Suspense>
        <NationBuilder nationId={params.nation} />
      </Suspense>
    </PreviewGate>
  );
}

/** The builder, after sending an old historical force link (?force=...) on to the force's own page */
function NationBuilder({ nationId }: { nationId: string }) {
  const router = useRouter();
  const forceParam = useSearchParams().get("force");
  const force = forceParam ? getForce(forceParam) : undefined;
  const battle = force && battleOf(force.id);
  useEffect(() => {
    if (force && battle) router.replace(forceHref(battle, force));
  }, [force, battle, router]);
  if (force && battle) return null;
  return <ArmyBuilder nationId={nationId} />;
}
