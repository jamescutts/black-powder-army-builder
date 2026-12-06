"use client";

import { Suspense, useEffect } from "react";
import { useSearchParams, useRouter } from "next/navigation";
import { getNation, nationHref } from "@/data";
import { getRuleset } from "@/data/rulesets";

// Legacy URL shim: this app originally lived at the site root, with the builder at
// /builder?nation=X. It now lives under /rules/black-powder/{supplement}/{nation}.
export default function LegacyRootBuilderRedirect() {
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
