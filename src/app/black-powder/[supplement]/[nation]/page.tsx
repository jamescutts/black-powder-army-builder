"use client";

import { Suspense, useEffect } from "react";
import { useParams, useRouter, useSearchParams } from "next/navigation";
import { getNation, previewOf } from "@/data";
import { battleOf, getForce } from "@/data/battles";
import { forceHref } from "@/lib/forces";
import { ArmyBuilder } from "@/components/ArmyBuilder";
import { PreviewGate } from "@/components/PreviewGate";

export default function BuilderPage() {
  const params = useParams<{ supplement: string; nation: string }>();
  const router = useRouter();

  const nation = getNation(params.nation);
  const nationValid = !!nation && nation.supplementId === params.supplement;

  useEffect(() => {
    if (!nationValid) {
      router.replace(nation ? `/black-powder/${nation.supplementId}` : "/black-powder");
    }
  }, [nationValid, nation, router]);

  if (!nationValid) return null;

  // Reads which saved list to open from the address (?list=...)
  return (
    <PreviewGate preview={previewOf(nation.supplementId)}>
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
