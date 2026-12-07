import { OG_SIZE, OG_TYPE } from "@/lib/og";
import { nationImage, nationParams } from "@/lib/rulesetPages";

// Each army's sharing image, so a shared list previews as its name, book and flag
export const alt = "A Pike & Shotte army list on Army Builder";
export const size = OG_SIZE;
export const contentType = OG_TYPE;

export function generateStaticParams() {
  return nationParams("pike-and-shotte");
}

export default async function Image({ params }: { params: Promise<{ supplement: string; nation: string }> }) {
  return nationImage("pike-and-shotte", (await params).nation);
}
