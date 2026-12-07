import { OG_SIZE, OG_TYPE } from "@/lib/og";
import { nationImage, nationParams } from "@/lib/rulesetPages";

// Each army's sharing image, so a shared list previews as its name, book and flag
export const alt = "A Black Powder army list on Army Builder";
export const size = OG_SIZE;
export const contentType = OG_TYPE;

export function generateStaticParams() {
  return nationParams("black-powder");
}

export default async function Image({ params }: { params: Promise<{ supplement: string; nation: string }> }) {
  return nationImage("black-powder", (await params).nation);
}
