import type { Metadata } from "next";
import { AccountUnlocked } from "@/components/account/AccountUnlocked";
import { pageMeta } from "@/lib/meta";

export const metadata: Metadata = {
  ...pageMeta({
    title: "Unlocked content",
    description: "The private previews unlocked in your Army Builder account.",
    path: "/account/unlocked",
  }),
  robots: { index: false },
};

export default function AccountUnlockedPage() {
  return <AccountUnlocked />;
}
