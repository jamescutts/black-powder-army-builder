"use client";

import { Suspense, useEffect } from "react";
import { useSearchParams, useRouter } from "next/navigation";
import { getNation, nationHref } from "@/data";
import { getRuleset } from "@/data/rulesets";

// Legacy URL shim: /black-powder/builder?nation=X now lives at /rules/black-powder/{supplement}/{nation}.
export default function LegacyBuilderRedirect() {
  return (
    <Suspense>
      <RedirectToNewUrl />
    </Suspense>
  );
}

function RedirectToNewUrl() {
  const searchParams = useSearchParams();
  const router = useRouter();

  useEffect(() => {
    const nationId = searchParams.get("nation");
    const nation = nationId ? getNation(nationId) : undefined;
    router.replace(nation ? nationHref(nation) : getRuleset("black-powder").href);
  }, [searchParams, router]);

  return null;
}
