import { forcesImage } from "@/lib/forceCards";
import { OG_SIZE, OG_TYPE } from "@/lib/og";

// The Historical forces page's sharing image; campaigns and battles have their own
export const alt = "Historical forces on Army Builder, over a painting of the Battle of Waterloo";
export const size = OG_SIZE;
export const contentType = OG_TYPE;

export default function Image() {
  return forcesImage();
}
