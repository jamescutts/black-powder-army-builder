import { initOpenNextCloudflareForDev } from "@opennextjs/cloudflare";

// `next dev` gets the Worker's bindings (D1, email) from wrangler.jsonc, run locally
initOpenNextCloudflareForDev();

// One id per build. The service worker (app/sw.js) names its caches after it, so each deploy replaces
// the last one's saved copy of the site, and the page uses it to tell whether the worker matches it.
const buildVersion = Date.now().toString(36);

/** @type {import('next').NextConfig} */
const nextConfig = {
  env: { NEXT_PUBLIC_BUILD_VERSION: buildVersion },
  // Old links and bookmarks follow pages that have moved: historical forces from under Black Powder to a page
  // of their own, and the rule sets (and their books and armies) under /rules
  async redirects() {
    const rulesets = ["black-powder", "pike-and-shotte", "hail-caesar"];
    return [
      { source: "/black-powder/historical-forces", destination: "/forces", permanent: true },
      { source: "/black-powder/historical-forces/:path*", destination: "/forces/:path*", permanent: true },
      ...rulesets.flatMap((r) => [
        { source: `/${r}`, destination: `/rules/${r}`, permanent: true },
        { source: `/${r}/:path*`, destination: `/rules/${r}/:path*`, permanent: true },
      ]),
    ];
  },
};

export default nextConfig;
