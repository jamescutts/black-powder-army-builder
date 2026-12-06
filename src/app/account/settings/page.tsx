import type { Metadata } from "next";
import { AccountSettings } from "@/components/account/AccountSettings";
import { pageMeta } from "@/lib/meta";

export const metadata: Metadata = {
  ...pageMeta({ title: "Account settings", description: "Your Army Builder account's settings.", path: "/account/settings" }),
  robots: { index: false },
};

export default function AccountSettingsPage() {
  return <AccountSettings />;
}
