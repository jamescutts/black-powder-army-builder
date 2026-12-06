import { OG_SIZE } from "@/lib/og";
import { nationImage, nationParams } from "@/lib/rulesetPages";

// Each army's sharing image, so a shared list previews as its name, book and flag
export const alt = "A Beyond the Gates of Antares army list on Army Builder";
export const size = OG_SIZE;
export const contentType = "image/png";

export function generateStaticParams() {
  return nationParams("gates-of-antares");
}

export default async function Image({ params }: { params: Promise<{ supplement: string; nation: string }> }) {
  return nationImage("gates-of-antares", (await params).nation);
}
