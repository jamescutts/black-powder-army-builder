"use client";

import { Card, Text } from "@mantine/core";
import { allSupplements } from "@/data";
import { useUnlockedPreviews } from "@/lib/preview";
import { UnlockedPreviews } from "@/components/MyArmies";
import { AccountSection } from "./AccountShell";

/** The private previews unlocked in the account, or a note on how they come to be when there are none */
export function AccountUnlocked() {
  const unlocked = useUnlockedPreviews();
  const any = allSupplements.some((s) => s.preview && unlocked?.has(s.preview));
  return (
    <AccountSection
      title="Unlocked content"
      intro="Private previews of books not listed for everyone yet. Unlocked ones are saved to your account, so they open on every device you sign in on."
    >
      {unlocked && !any ? (
        <Card withBorder radius="md" padding="lg">
          <Text size="sm" c="dimmed">
            Nothing unlocked yet. If you’re given a preview link, open it while you’re signed in, and the preview is
            kept here.
          </Text>
        </Card>
      ) : (
        <UnlockedPreviews />
      )}
    </AccountSection>
  );
}
