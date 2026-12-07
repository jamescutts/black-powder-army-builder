import { OG_SIZE, OG_TYPE } from "@/lib/og";
import { rulesetImage } from "@/lib/rulesetPages";

// The Pike & Shotte picker's sharing image; supplements and armies have their own
export const alt = "Pike & Shotte army lists on Army Builder";
export const size = OG_SIZE;
export const contentType = OG_TYPE;

export default function Image() {
  return rulesetImage("pike-and-shotte");
}
