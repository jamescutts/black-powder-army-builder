import type { Metadata } from "next";
import { SupplementPage, supplementMetadata, supplementParams } from "@/lib/rulesetPages";

export function generateStaticParams() {
  return supplementParams("pike-and-shotte");
}

export async function generateMetadata({ params }: { params: Promise<{ supplement: string }> }): Promise<Metadata> {
  return supplementMetadata("pike-and-shotte", (await params).supplement);
}

export default async function PikeAndShotteSupplementPage({ params }: { params: Promise<{ supplement: string }> }) {
  return <SupplementPage rulesetId="pike-and-shotte" id={(await params).supplement} />;
}
