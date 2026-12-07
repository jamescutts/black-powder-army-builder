import { campaignsWithBattles } from "@/data/battles";
import { campaignImage } from "@/lib/forceCards";
import { OG_SIZE, OG_TYPE } from "@/lib/og";

// Each campaign's sharing image: its painting, dates and battles, with its chief commanders' portraits
export const alt = "A campaign's historical forces on Army Builder: a painting of the campaign, with its commanders' portraits";
export const size = OG_SIZE;
export const contentType = OG_TYPE;

export function generateStaticParams() {
  return campaignsWithBattles(true).map((c) => ({ campaign: c.id }));
}

export default async function Image({ params }: { params: Promise<{ campaign: string }> }) {
  return campaignImage((await params).campaign);
}
