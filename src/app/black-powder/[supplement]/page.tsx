import type { Metadata } from "next";
import { notFound } from "next/navigation";
import { allSupplements, getSupplement, getNationsForSupplement } from "@/data";
import { pageMeta } from "@/lib/meta";
import { SupplementNationPicker } from "@/components/SupplementNationPicker";
import { PreviewGate } from "@/components/PreviewGate";

// Built ahead of time, so the installed app can save every page for use offline (app/sw.js); those in private
// preview too, shown only to those who've unlocked them
export function generateStaticParams() {
  return allSupplements.map((s) => ({ supplement: s.id }));
}

export async function generateMetadata({
  params,
}: {
  params: Promise<{ supplement: string }>;
}): Promise<Metadata> {
  const supplement = getSupplement((await params).supplement);
  if (!supplement) return {};
  const count = getNationsForSupplement(supplement.id).length;
  return pageMeta({
    title: `${supplement.name} · Black Powder`,
    description: `${supplement.blurb} ${count} army ${count === 1 ? "list" : "lists"} to build from.`,
    path: `/black-powder/${supplement.id}`,
    noindex: !!supplement.preview,
  });
}

export default async function SupplementPage({
  params,
}: {
  params: Promise<{ supplement: string }>;
}) {
  const { supplement } = await params;
  const found = getSupplement(supplement);
  if (!found) notFound();
  return (
    <PreviewGate preview={found.preview}>
      <SupplementNationPicker initialSupplementId={supplement} />
    </PreviewGate>
  );
}
