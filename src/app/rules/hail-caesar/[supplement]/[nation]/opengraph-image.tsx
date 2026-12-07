import { OG_SIZE, OG_TYPE } from "@/lib/og";
import { nationImage, nationParams } from "@/lib/rulesetPages";

// Each army's sharing image, so a shared list previews as its name, book and flag
export const alt = "A Hail Caesar army list on Army Builder";
export const size = OG_SIZE;
export const contentType = OG_TYPE;

export function generateStaticParams() {
  return nationParams("hail-caesar");
}

export default async function Image({ params }: { params: Promise<{ supplement: string; nation: string }> }) {
  return nationImage("hail-caesar", (await params).nation);
}
