import flags from "@/data/regimental-flags.json";

/** What we know of a regiment's flag, by its picture's path: whose it was, its colours, and where they're from */
export interface RegimentalFlagInfo {
  /** e.g. "Philip Skippon's Regiment of Foot" */
  regiment: string;
  /** Its colours in our words, e.g. "Blue, with white roundels; a St George's cross in the canton" */
  colours: string;
  /** The page they're described on */
  source: string;
}

export const REGIMENTAL_FLAGS = flags as Record<string, RegimentalFlagInfo>;

/** A tooltip for a regiment's flag: whose, its colours, and that it's drawn from its description */
export function regimentFlagTitle(src: string): string {
  const info = REGIMENTAL_FLAGS[src];
  return info ? `${info.regiment}: ${info.colours} (drawn from the BCW Project's description)` : "The regiment's flag";
}

/** A regiment's own flag, small, before its name in the roster */
export function RegimentFlag({ src }: { src?: string }) {
  if (!src) return null;
  const title = regimentFlagTitle(src);
  return <img src={src} alt="" title={title} className="regiment-flag" />;
}
