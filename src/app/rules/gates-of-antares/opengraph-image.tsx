import { OG_SIZE } from "@/lib/og";
import { rulesetImage } from "@/lib/rulesetPages";

// The Beyond the Gates of Antares picker's sharing image; supplements and armies have their own
export const alt = "Beyond the Gates of Antares army lists on Army Builder";
export const size = OG_SIZE;
export const contentType = "image/png";

export default function Image() {
  return rulesetImage("gates-of-antares", []);
}
