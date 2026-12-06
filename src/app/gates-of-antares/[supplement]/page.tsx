import type { Metadata } from "next";
import { SupplementPage, supplementMetadata, supplementParams } from "@/lib/rulesetPages";

export function generateStaticParams() {
  return supplementParams("gates-of-antares");
}

export async function generateMetadata({ params }: { params: Promise<{ supplement: string }> }): Promise<Metadata> {
  return supplementMetadata("gates-of-antares", (await params).supplement);
}

export default async function GatesOfAntaresSupplementPage({ params }: { params: Promise<{ supplement: string }> }) {
  return <SupplementPage rulesetId="gates-of-antares" id={(await params).supplement} />;
}
