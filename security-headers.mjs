// The site's security headers, in one place: next.config.mjs sends them with every page and API response, and
// writes them to public/_headers too, for the files Cloudflare serves straight from the Worker's static assets
// (scripts, styles, images, fonts), which never reach Next.

// Where pages may load things from besides the site itself: Wikimedia's images (a few paintings are shown from
// there, and the offline worker keeps copies) and the ArcGIS map tiles under the campaign maps
const IMAGES = ["https://thumb.wikimedia.org", "https://upload.wikimedia.org", "https://server.arcgisonline.com"];

// Cloudflare Web Analytics: Cloudflare adds its beacon script to each page as it serves it, and the beacon reports
// the visit (cookieless, no personal data) back to Cloudflare
const ANALYTICS_SCRIPT = "https://static.cloudflareinsights.com";
const ANALYTICS_REPORT = "https://cloudflareinsights.com";

/**
 * The Content Security Policy. Scripts may run inline ('unsafe-inline'): the pages are prerendered, so they can't
 * carry a fresh nonce per request, and Next and the layout both put small scripts in the page. What it does stop is
 * loading scripts, frames, fonts or anything else from other sites, the page being framed, and forms posting
 * elsewhere. The PDF roster (@react-pdf) needs WebAssembly, fetched from a data: URL, for its layout engine, and a
 * worker made from a blob: URL; `next dev` needs eval for its fast refresh.
 */
function contentSecurityPolicy(dev) {
  return [
    "default-src 'self'",
    `script-src 'self' 'unsafe-inline' 'wasm-unsafe-eval' ${ANALYTICS_SCRIPT}${dev ? " 'unsafe-eval'" : ""}`,
    "style-src 'self' 'unsafe-inline'",
    `img-src 'self' data: blob: ${IMAGES.join(" ")}`,
    "font-src 'self' data:",
    `connect-src 'self' data: blob: ${IMAGES.join(" ")} ${ANALYTICS_REPORT}${dev ? " ws:" : ""}`,
    "worker-src 'self' blob:",
    "manifest-src 'self'",
    "frame-src 'none'",
    "object-src 'none'",
    "base-uri 'self'",
    "form-action 'self'",
    "frame-ancestors 'none'",
    ...(dev ? [] : ["upgrade-insecure-requests"]),
  ].join("; ");
}

/** The headers, as Next's `headers()` wants them */
export function securityHeaders(dev = false) {
  return [
    { key: "Content-Security-Policy", value: contentSecurityPolicy(dev) },
    // HTTPS only, for a year, here and below (the site has no subdomains of its own)
    ...(dev ? [] : [{ key: "Strict-Transport-Security", value: "max-age=31536000; includeSubDomains" }]),
    { key: "X-Content-Type-Options", value: "nosniff" },
    // Not in a frame on another site (as frame-ancestors, for browsers that predate it)
    { key: "X-Frame-Options", value: "DENY" },
    // Other sites learn only that a visitor came from here, not which page (or list) they were on
    { key: "Referrer-Policy", value: "strict-origin-when-cross-origin" },
    {
      key: "Permissions-Policy",
      value: "camera=(), microphone=(), geolocation=(), payment=(), usb=(), browsing-topics=()",
    },
    // A page opened from here can't reach back into it, and vice versa
    { key: "Cross-Origin-Opener-Policy", value: "same-origin" },
  ];
}

/** The same, as Cloudflare's _headers file: for every path */
export function headersFile() {
  return [
    "# Written by next.config.mjs from security-headers.mjs: edit that, not this",
    "/*",
    ...securityHeaders(false).map(({ key, value }) => `  ${key}: ${value}`),
    "",
  ].join("\n");
}
