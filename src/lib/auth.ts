import { betterAuth } from "better-auth";
import { drizzleAdapter } from "better-auth/adapters/drizzle";
import { magicLink } from "better-auth/plugins/magic-link";
import { drizzle } from "drizzle-orm/d1";
import { getCloudflareContext } from "@opennextjs/cloudflare";
import * as schema from "@/db/schema";
import { SITE_NAME } from "@/lib/meta";

const FROM = { name: SITE_NAME, email: "signin@builder.shakosandsprues.com" };
const LINK_MINUTES = 15;

/** The accounts database (D1, through Drizzle) for the current request */
export async function getDb() {
  const { env } = await getCloudflareContext({ async: true });
  return drizzle(env.DB, { schema });
}

/**
 * Better Auth for one request. D1 and the email sender are bindings, which only exist inside a request
 * on the Worker, so it's built per request rather than once at import. Its address is the request's own,
 * so sign-in links point back at whichever host sent them (the site, a preview, or localhost).
 */
export async function getAuth(request: Request) {
  const { env } = await getCloudflareContext({ async: true });
  const db = await getDb();
  // Without it sessions would be signed with a default anyone could know, so the live site refuses to run
  if (!env.BETTER_AUTH_SECRET && process.env.NODE_ENV === "production") throw new Error("BETTER_AUTH_SECRET is not set");

  return betterAuth({
    baseURL: new URL(request.url).origin,
    secret: env.BETTER_AUTH_SECRET,
    advanced: {
      // The visitor's address as Cloudflare saw it: unlike X-Forwarded-For, a visitor can't set it themselves, so
      // they can't dodge the rate limits below by sending a different one each time
      ipAddress: { ipAddressHeaders: ["cf-connecting-ip"] },
    },
    rateLimit: {
      // Counted in D1, so the limits hold across all of the Worker's instances, not just the one a request reaches
      storage: "database",
      customRules: {
        // Each request sends an email: a few at a time per address, so the form can't be used to flood an inbox
        "/sign-in/magic-link": { window: 10 * 60, max: 5 },
        // Read on every page: counting it would write to D1 on every page view, and it only reads the session
        "/get-session": false,
      },
    },
    database: drizzleAdapter(db, { provider: "sqlite", schema }),
    // From Settings on My account; it needs a recent sign-in (within a day), and its saved armies go with it
    user: { deleteUser: { enabled: true } },
    session: {
      expiresIn: 60 * 60 * 24 * 60, // signed in for 60 days…
      updateAge: 60 * 60 * 24, // …renewed at most once a day while in use
    },
    plugins: [
      magicLink({
        expiresIn: LINK_MINUTES * 60,
        sendMagicLink: async ({ email, url }) => {
          if (process.env.NODE_ENV !== "production") console.log(`[auth] sign-in link for ${email}: ${url}`);
          if (!env.EMAIL) {
            if (process.env.NODE_ENV === "production") throw new Error("EMAIL binding missing");
            return;
          }
          await env.EMAIL.send({
            from: FROM,
            to: email,
            subject: `Sign in to ${SITE_NAME}`,
            text: `Follow this link to sign in to ${SITE_NAME}:\n\n${url}\n\nIt works once, for the next ${LINK_MINUTES} minutes. If you didn't ask to sign in, you can ignore this email.`,
            html: signInEmail(url),
          });
        },
      }),
    ],
  });
}

export type Auth = Awaited<ReturnType<typeof getAuth>>;

function signInEmail(url: string): string {
  const href = url.replace(/&/g, "&amp;").replace(/"/g, "&quot;");
  return `<!doctype html><html><body style="margin:0;padding:24px;background:#f5efe2;font-family:Georgia,serif;color:#33200f">
<table role="presentation" width="100%" style="max-width:480px;margin:0 auto;background:#fffaf0;border:1px solid #d8c9a8;border-radius:8px">
<tr><td style="padding:28px">
<h1 style="margin:0 0 16px;font-size:22px">Sign in to ${SITE_NAME}</h1>
<p style="margin:0 0 24px;font-size:16px;line-height:1.5">Press the button to sign in. The link works once, for the next ${LINK_MINUTES} minutes.</p>
<p style="margin:0 0 24px"><a href="${href}" style="display:inline-block;background:#33200f;color:#fffaf0;text-decoration:none;padding:12px 20px;border-radius:6px;font-size:16px">Sign in</a></p>
<p style="margin:0 0 6px;font-size:13px;color:#6b5a44;line-height:1.5">Or open this link:</p>
<p style="margin:0 0 24px;font-size:13px;line-height:1.5;word-break:break-all"><a href="${href}" style="color:#7a4a1e">${href}</a></p>
<p style="margin:0;font-size:13px;color:#6b5a44;line-height:1.5">If you didn't ask to sign in, you can ignore this email.</p>
</td></tr></table></body></html>`;
}
