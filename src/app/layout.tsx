import "@mantine/core/styles.css";
import "./globals.css";

import type { Metadata, Viewport } from "next";
import { ColorSchemeScript, MantineProvider, mantineHtmlProps } from "@mantine/core";
import { bodyFont, headingFont, scriptFont } from "./fonts";
import { theme } from "@/theme";
import { SITE_DESCRIPTION, SITE_NAME, SITE_URL, pageMeta } from "@/lib/meta";
import { SiteHeader } from "@/components/SiteHeader";
import { SiteFooter } from "@/components/SiteFooter";
import { SiteChrome } from "@/components/SiteChrome";
import { OfflineSupport } from "@/components/OfflineSupport";
import { CloudSync } from "@/components/CloudSync";
import { CATCH_INSTALL_PROMPT } from "@/lib/installPrompt";
import { MARK_APP_MODE } from "@/lib/appMode";
import { MARK_OFFLINE } from "@/lib/offline";

// Site-wide defaults; each page adds its own title, description and address (see pageMeta). No canonical
// address or sharing URL here, or pages without their own (like the old /builder redirects) would claim
// to be the home page.
const { alternates: _alternates, openGraph: siteOpenGraph, ...siteMeta } = pageMeta({
  description: SITE_DESCRIPTION,
  path: "/",
});
export const metadata: Metadata = {
  metadataBase: new URL(SITE_URL),
  ...siteMeta,
  title: { default: SITE_NAME, template: `%s | ${SITE_NAME}` },
  applicationName: SITE_NAME,
  openGraph: { ...siteOpenGraph, url: undefined },
};

// Cloudflare Web Analytics' site token for builder.shakosandsprues.com (public: it's in every page). The beacon
// counts visits without cookies or personal data; security-headers.mjs lets it load and report. Only in a
// production build, so `next dev` visits aren't counted.
const ANALYTICS_TOKEN = "c3f403d4724b4a42b27ac4071a251d66";
const ANALYTICS = process.env.NODE_ENV === "production";

// Browser chrome on phones matches the header band
export const viewport: Viewport = {
  themeColor: "#33200f",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html
      lang="en"
      {...mantineHtmlProps}
      className={`${bodyFont.variable} ${headingFont.variable} ${scriptFont.variable}`}
    >
      <head>
        <ColorSchemeScript defaultColorScheme="light" forceColorScheme="light" />
        <script dangerouslySetInnerHTML={{ __html: MARK_APP_MODE }} />
        <script dangerouslySetInnerHTML={{ __html: MARK_OFFLINE }} />
        <script dangerouslySetInnerHTML={{ __html: CATCH_INSTALL_PROMPT }} />
        {ANALYTICS && (
          <script
            type="module"
            defer
            src="https://static.cloudflareinsights.com/beacon.min.js"
            data-cf-beacon={JSON.stringify({ token: ANALYTICS_TOKEN })}
          />
        )}
      </head>
      <body>
        <MantineProvider theme={theme} defaultColorScheme="light" forceColorScheme="light">
          {/* Column layout keeps the footer at the bottom of short pages */}
          <div className="site-shell">
            <SiteChrome>
              <SiteHeader />
            </SiteChrome>
            <main className="site-main">{children}</main>
            <SiteChrome>
              <SiteFooter />
            </SiteChrome>
          </div>
          <OfflineSupport />
          <CloudSync />
        </MantineProvider>
      </body>
    </html>
  );
}
