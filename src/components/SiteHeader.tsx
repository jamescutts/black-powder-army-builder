"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { usePathname } from "next/navigation";
import { IconUserCircle, IconWifiOff } from "@tabler/icons-react";
import { SiteSearch } from "./SiteSearch";
import { listSaved, LISTS_CHANGED_EVENT } from "@/lib/storage";
import { useSwipeNav } from "@/lib/useSwipeNav";
import { RULES_PATH } from "@/data/rulesets";
import { useSession } from "@/lib/authClient";

// `short` is shown on a phone, where the menu's items don't fit at full length. So is `wide`: an item left out
// there, as Home is, where the site's name above goes home
const NAV: { href: string; label: string; short?: string; wide?: boolean }[] = [
  { href: "/", label: "Home", wide: true },
  { href: RULES_PATH, label: "Rules" },
  { href: "/forces", label: "Historical forces", short: "Battles" },
];

/**
 * A dark ink band across the top: the site name (the same on every page, in the script face), tagline,
 * an Offline pill while there's no connection, search and your account, then the main menu below, which shows where you are, with My armies at its far end.
 */
export function SiteHeader() {
  const pathname = usePathname();
  // The longest link the address starts with is where you are
  const current = NAV.filter((i) => (i.href === "/" ? pathname === "/" : pathname.startsWith(i.href))).sort(
    (a, b) => b.href.length - a.href.length
  )[0]?.href;
  const isActive = (href: string) => href === current;
  const savedCount = useSavedCount();
  const { data: session } = useSession();
  // On touch screens, swiping sideways moves between these menu pages (lib/useSwipeNav.ts)
  useSwipeNav();

  return (
    <header className="site-header">
      <div className="site-inner">
        <div className="site-header-top">
          <Link href="/" className="site-brand">
            <span className="site-brand-script">Army Builder</span>
          </Link>
          <span className="site-header-muted site-header-tagline">
            Points calculators for tabletop wargame army lists
          </span>
          {/* Only while there's no connection (lib/offline.ts): everything but links to other sites still works */}
          <span className="offline-pill offline-only" role="status">
            <IconWifiOff size={14} aria-hidden />
            Offline<span className="offline-pill-more"> · your armies are saved on this device</span>
          </span>
          <SiteSearch />
          {/* Your account sits with search rather than in the menu: it's about you, not a part of the site */}
          <Link
            href={session ? "/account" : "/sign-in"}
            className="site-account-button"
            data-active={pathname.startsWith("/account") || undefined}
            aria-current={pathname === "/account" ? "page" : undefined}
            aria-label={session ? `Account (${session.user.email})` : "Sign in"}
            title={session ? session.user.email : undefined}
          >
            <IconUserCircle size={18} aria-hidden />
            <span className="site-account-label">{session ? "Account" : "Sign in"}</span>
          </Link>
        </div>

        <nav aria-label="Main" className="topnav">
          {NAV.map((item) => (
            <Link
              key={item.href}
              href={item.href}
              className={item.wide ? "topnav-link topnav-wide-only" : "topnav-link"}
              data-active={isActive(item.href) || undefined}
              aria-current={pathname === item.href ? "page" : undefined}
              aria-label={item.short ? item.label : undefined}
            >
              {item.short ? (
                <>
                  <span className="topnav-label-full">{item.label}</span>
                  <span className="topnav-label-short" aria-hidden>
                    {item.short}
                  </span>
                </>
              ) : (
                item.label
              )}
            </Link>
          ))}
          <Link
            href="/armies"
            className="topnav-link topnav-end"
            data-active={pathname === "/armies" || undefined}
            aria-current={pathname === "/armies" ? "page" : undefined}
            aria-label="My armies"
          >
            <span className="topnav-label-full">My armies</span>
            <span className="topnav-label-short" aria-hidden>
              Armies
            </span>
            {savedCount > 0 && (
              <span className="topnav-count" aria-label={`${savedCount} saved`}>
                {savedCount}
              </span>
            )}
          </Link>
        </nav>
      </div>
    </header>
  );
}

/** How many armies are saved in this browser, kept up to date as they're saved and deleted */
function useSavedCount(): number {
  const [count, setCount] = useState(0);
  useEffect(() => {
    const refresh = () => setCount(listSaved().length);
    refresh();
    window.addEventListener(LISTS_CHANGED_EVENT, refresh);
    window.addEventListener("storage", refresh);
    return () => {
      window.removeEventListener(LISTS_CHANGED_EVENT, refresh);
      window.removeEventListener("storage", refresh);
    };
  }, []);
  return count;
}
