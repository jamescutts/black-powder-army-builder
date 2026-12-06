"use client";

import { usePathname } from "next/navigation";

// Pages that stand on their own, without the site's header and footer: signing in
const STANDALONE = ["/sign-in"];

/** The site's header or footer, left out on a standalone page */
export function SiteChrome({ children }: { children: React.ReactNode }) {
  const pathname = usePathname().replace(/\/$/, "");
  return STANDALONE.includes(pathname) ? null : children;
}
