import type { CSSProperties } from "react";
import type { HistoricalArt } from "@/data/types";

/**
 * A painting's style where it fills its frame (object-fit: cover): its focus, and, for a scan with a crop, a zoom
 * that trims the paper, border and caption round the picture. The zoom is about the point that takes each cropped
 * edge to the frame's edge, so an uneven margin (a caption under the picture) is trimmed on its own side.
 */
export function artStyle(art: HistoricalArt, focus?: string): CSSProperties {
  const style: CSSProperties & Record<string, string> = {};
  const position = art.focus ?? focus;
  if (position) style.objectPosition = position;
  if (art.crop) {
    const [left, top, right, bottom] = art.crop;
    const zoom = 1 / Math.min(1 - (left + right) / 100, 1 - (top + bottom) / 100);
    const origin = (a: number, b: number) => (a + b > 0 ? (a / (a + b)) * 100 : 50);
    style["--art-zoom"] = String(zoom);
    style["--art-origin"] = `${origin(left, right)}% ${origin(top, bottom)}%`;
  }
  return style;
}
