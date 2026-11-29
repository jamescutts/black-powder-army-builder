import type { Metadata } from "next";

// The site's public address, for full links in sharing previews, the sitemap and robots.txt.
// Override with NEXT_PUBLIC_SITE_URL (e.g. on a preview deployment).
export const SITE_URL = (process.env.NEXT_PUBLIC_SITE_URL ?? "https://builder.shakosandsprues.com").replace(/\/$/, "");
export const SITE_NAME = "Army Builder";
export const SITE_DESCRIPTION =
  "Points calculators for tabletop wargame army lists. Build a Black Powder army, check it against the book's limits and print or save your roster.";

/**
 * Metadata for one page: its title (with " | Army Builder" added), description and address, with
 * matching Open Graph and Twitter details. Next replaces openGraph wholesale rather than merging it, so
 * every page sets the whole object here. Sharing images come from the opengraph-image files.
 */
export function pageMeta({
  title,
  description,
  path,
  noindex = false,
}: {
  title?: string;
  description: string;
  path: string;
  /** A page in private preview (lib/preview.ts): kept out of search engines */
  noindex?: boolean;
}): Metadata {
  // A page in preview doesn't name what's in it, in the browser's tab or a link's preview, to those who haven't
  // unlocked it (its title is written before anyone has)
  if (noindex) {
    title = "Private preview";
    description = `A page in private preview on ${SITE_NAME}.`;
  }
  const fullTitle = title ? `${title} | ${SITE_NAME}` : SITE_NAME;
  return {
    ...(noindex ? { robots: { index: false, follow: false } } : {}),
    // The full title, so it doesn't depend on which layout's title template reaches the page
    ...(title ? { title: { absolute: fullTitle } } : {}),
    description,
    alternates: { canonical: path },
    openGraph: {
      type: "website",
      siteName: SITE_NAME,
      locale: "en_GB",
      url: path,
      title: fullTitle,
      description,
    },
    twitter: { card: "summary_large_image", title: fullTitle, description },
  };
}

/** Where tips go, from the footer's support band and the app's About section */
export const KOFI_URL = "https://ko-fi.com/shakosandsprues/tip";
