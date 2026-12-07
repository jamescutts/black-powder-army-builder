import type { Metadata } from "next";
import { AccountOverview } from "@/components/account/AccountOverview";
import { pageMeta, SITE_IMAGE } from "@/lib/meta";

export const metadata: Metadata = {
  ...pageMeta({
    title: "My account",
    description: "Your Army Builder account: your armies and unlocked content at a glance.",
    path: "/account",
    image: SITE_IMAGE,
  }),
  robots: { index: false },
};

export default function AccountPage() {
  return <AccountOverview />;
}
