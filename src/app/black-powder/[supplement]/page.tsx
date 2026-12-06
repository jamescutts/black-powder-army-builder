import type { Metadata } from "next";
import { SupplementPage, supplementMetadata, supplementParams } from "@/lib/rulesetPages";

export function generateStaticParams() {
  return supplementParams("black-powder");
}

export async function generateMetadata({ params }: { params: Promise<{ supplement: string }> }): Promise<Metadata> {
  return supplementMetadata("black-powder", (await params).supplement);
}

export default async function BlackPowderSupplementPage({ params }: { params: Promise<{ supplement: string }> }) {
  return <SupplementPage rulesetId="black-powder" id={(await params).supplement} />;
}
