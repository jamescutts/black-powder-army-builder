"use client";

import { usePathname } from "next/navigation";

/**
 * A plain-spoken disclaimer, the first row of the footer, shown only on pages that carry Warlord Games' supplements and army list content.
 */
export function SiteDisclaimer() {
  const pathname = usePathname();
  // The home page names the supplements too
  if (pathname !== "/" && !["/black-powder", "/pike-and-shotte", "/hail-caesar"].some((r) => pathname.startsWith(r))) return null;

  return (
    <section className="site-disclaimer" aria-label="Disclaimer">
      <div className="site-inner">
        <div className="site-disclaimer-row">
          <p className="site-disclaimer-label">Unofficial fan tool</p>
          <p className="site-disclaimer-text">
            <DisclaimerText />
          </p>
        </div>
      </div>
    </section>
  );
}

/** The disclaimer's wording, shared with the app's home page (AppHome), which has no footer */
export function DisclaimerText() {
  return (
    <>
      Army Builder is not affiliated with, endorsed by, or associated with{" "}
      <a href="https://www.warlordgames.com" target="_blank" rel="noreferrer">
        Warlord Games
      </a>{" "}
      in any way. <em>Black Powder</em>, <em>Pike &amp; Shotte</em>, all supplement titles, army list content and associated intellectual property
      are copyright &copy; Warlord Games. You&apos;ll still need the books to play: Army Builder only helps you build
      your lists and add up their points.
    </>
  );
}
