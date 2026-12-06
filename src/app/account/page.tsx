import type { Metadata } from "next";
import { AccountPanel } from "@/components/AccountPanel";
import { pageMeta } from "@/lib/meta";

// Signing in and out happens in the browser, so the page itself is the same for everyone
export const metadata: Metadata = {
  ...pageMeta({
    title: "My account",
    description: "Sign in to Army Builder with a link sent to your email.",
    path: "/account",
  }),
  robots: { index: false },
};

export default function AccountPage() {
  return <AccountPanel />;
}
