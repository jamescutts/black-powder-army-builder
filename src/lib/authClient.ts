"use client";

import { createAuthClient } from "better-auth/react";
import { magicLinkClient } from "better-auth/client/plugins";

/** Signing in by emailed link, and the signed-in user, in the browser */
export const authClient = createAuthClient({ plugins: [magicLinkClient()] });
export const { useSession, signOut } = authClient;
