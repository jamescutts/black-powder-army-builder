import type { HistoricalArt } from "@/data/types";

/** A commander's portrait, small and round with the force cards' gold rim, beside his name in the builder */
export function CommanderPortrait({ art }: { art: HistoricalArt | undefined }) {
  if (!art) return null;
  const who = `${art.title}, ${art.artist}${art.date ? `, ${art.date}` : ""}`;
  return (
    <span className="force-portrait commander-portrait" data-arms={art.arms || undefined} title={who}>
      {/* eslint-disable-next-line @next/next/no-img-element -- a Commons picture, as the force cards' are */}
      <img src={art.src} alt={who} style={{ objectPosition: art.focus ?? "50% 20%" }} loading="lazy" />
    </span>
  );
}
