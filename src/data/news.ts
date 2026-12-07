import { RULES_PATH } from "@/data/rulesets";

/**
 * What's new on the site, newest first. The browser's home page shows the newest as a pill over its title, once
 * for each visitor (components/HomeView.tsx), and not at all once it's a few weeks old. Add an entry with anything
 * a returning visitor would want to know about: a rule set, a book or a feature.
 */
export interface NewsItem {
  /** Remembered in the browser once shown, so a new entry needs an id of its own */
  id: string;
  /** When it went live, as YYYY-MM-DD */
  date: string;
  /** What's new, in a few words */
  title: string;
  /** Where to see it */
  href: string;
}

export const NEWS: NewsItem[] = [
  {
    id: "hail-caesar-and-pike-and-shotte",
    date: "2026-12-06",
    title: "Hail Caesar and Pike & Shotte: 8 books, 89 army lists",
    href: RULES_PATH,
  },
  {
    id: "accounts",
    date: "2026-12-06",
    title: "Accounts: your armies on every device",
    href: "/sign-in",
  },
];

/** How long the newest entry is shown for, after which the pill goes until there's another */
export const NEWS_FRESH_DAYS = 45;
