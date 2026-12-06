import type { Metadata } from "next";
import { SupplementPage, supplementMetadata, supplementParams } from "@/lib/rulesetPages";

export function generateStaticParams() {
  return supplementParams("hail-caesar");
}

export async function generateMetadata({ params }: { params: Promise<{ supplement: string }> }): Promise<Metadata> {
  return supplementMetadata("hail-caesar", (await params).supplement);
}

export default async function HailCaesarSupplementPage({ params }: { params: Promise<{ supplement: string }> }) {
  return <SupplementPage rulesetId="hail-caesar" id={(await params).supplement} />;
}
