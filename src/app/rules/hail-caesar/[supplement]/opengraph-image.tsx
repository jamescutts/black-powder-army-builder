import { OG_SIZE, OG_TYPE } from "@/lib/og";
import { supplementImage, supplementParams } from "@/lib/rulesetPages";

// Each supplement's sharing image: its name, with the flags of up to two of its armies
export const alt = "A Hail Caesar supplement on Army Builder";
export const size = OG_SIZE;
export const contentType = OG_TYPE;

export function generateStaticParams() {
  return supplementParams("hail-caesar");
}

export default async function Image({ params }: { params: Promise<{ supplement: string }> }) {
  return supplementImage("hail-caesar", (await params).supplement);
}
