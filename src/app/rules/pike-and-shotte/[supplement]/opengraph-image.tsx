import { OG_SIZE, OG_TYPE } from "@/lib/og";
import { supplementImage, supplementParams } from "@/lib/rulesetPages";

// Each supplement's sharing image: its name, with the flags of up to two of its armies
export const alt = "A Pike & Shotte supplement on Army Builder";
export const size = OG_SIZE;
export const contentType = OG_TYPE;

export function generateStaticParams() {
  return supplementParams("pike-and-shotte");
}

export default async function Image({ params }: { params: Promise<{ supplement: string }> }) {
  return supplementImage("pike-and-shotte", (await params).supplement);
}
