import { OG_SIZE } from "@/lib/og";
import { supplementImage, supplementParams } from "@/lib/rulesetPages";

// Each supplement's sharing image: its name, with the flags of up to two of its armies
export const alt = "A Black Powder supplement on Army Builder";
export const size = OG_SIZE;
export const contentType = "image/png";

export function generateStaticParams() {
  return supplementParams("black-powder");
}

export default async function Image({ params }: { params: Promise<{ supplement: string }> }) {
  return supplementImage("black-powder", (await params).supplement);
}
