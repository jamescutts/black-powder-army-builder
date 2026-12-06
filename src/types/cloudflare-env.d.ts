// The Worker's bindings and secrets (wrangler.jsonc), as getCloudflareContext().env sees them
interface CloudflareEmailSender {
  send(message: {
    from: string | { name: string; email: string };
    to: string | string[];
    subject: string;
    text?: string;
    html?: string;
  }): Promise<unknown>;
}

declare global {
  interface CloudflareEnv {
    DB: D1Database;
    EMAIL?: CloudflareEmailSender;
    /** Signs session cookies: `wrangler secret put BETTER_AUTH_SECRET`, and in .dev.vars for local runs */
    BETTER_AUTH_SECRET?: string;
  }
}

export {};
