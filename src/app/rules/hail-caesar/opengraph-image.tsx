import { OG_SIZE } from "@/lib/og";
import { rulesetImage } from "@/lib/rulesetPages";

// The Hail Caesar picker's sharing image; supplements and armies have their own
export const alt = "Hail Caesar army lists on Army Builder";
export const size = OG_SIZE;
export const contentType = "image/png";

export default function Image() {
  return rulesetImage("hail-caesar", ["/flags/rose-york.svg", "/flags/rose-lancaster.svg"]);
}
