import { everyBattle } from "@/data/battles";
import { battleImage } from "@/lib/forceCards";
import { OG_SIZE, OG_TYPE } from "@/lib/og";

// Each battle's sharing image, which its forces' pages share too: its painting, date and forces, with each side's
// commander under his flags
export const alt = "A battle's historical forces on Army Builder: a painting of the battle, with each side's commander and flags";
export const size = OG_SIZE;
export const contentType = OG_TYPE;

export function generateStaticParams() {
  return everyBattle.map((b) => ({ campaign: b.campaign, battle: b.id }));
}

export default async function Image({ params }: { params: Promise<{ campaign: string; battle: string }> }) {
  const { campaign, battle } = await params;
  return battleImage(campaign, battle);
}
