"use client";

import Link from "next/link";
import { useSyncExternalStore } from "react";
import { Button, Group, Modal, Stack, Text } from "@mantine/core";
import { IconEye } from "@tabler/icons-react";
import { allSupplements } from "@/data";
import { everyCampaign } from "@/data/battles";
import { acknowledgeUnlocked, useJustUnlocked } from "@/lib/preview";
import { DISCLAIMER_ACKNOWLEDGED_EVENT, disclaimerAcknowledged } from "./DisclaimerModal";

function subscribeDisclaimer(listener: () => void) {
  window.addEventListener(DISCLAIMER_ACKNOWLEDGED_EVENT, listener);
  return () => window.removeEventListener(DISCLAIMER_ACKNOWLEDGED_EVENT, listener);
}

/**
 * Says so when a link's preview code has just unlocked a private preview (lib/preview.ts): what it is, and where to
 * find it from now on. It waits for the disclaimer, which a first visit opens, to be acknowledged first.
 */
export function PreviewUnlockedModal() {
  const unlocked = useJustUnlocked();
  // Whether the disclaimer is out of the way: acknowledged before, or just now (false on the server)
  const disclaimerDone = useSyncExternalStore(subscribeDisclaimer, disclaimerAcknowledged, () => false);

  const books = allSupplements.filter((s) => s.preview && unlocked.includes(s.preview));
  // Campaigns written from them, now listed under Historical forces too
  const campaigns = everyCampaign.filter((c) => c.preview && unlocked.includes(c.preview));
  const opened = disclaimerDone && books.length > 0;

  return (
    <Modal
      opened={opened}
      onClose={acknowledgeUnlocked}
      centered
      title={
        <Group gap="xs" wrap="nowrap">
          <IconEye size={20} aria-hidden color="var(--mantine-color-green-6)" />
          <span>Preview unlocked</span>
        </Group>
      }
      styles={{ title: { fontWeight: 700, color: "var(--mantine-color-brown-8)" } }}
    >
      <Stack gap="md">
        {books.map((b) => (
          <Stack key={b.id} gap={4}>
            <Text ff="heading" fw={600} fz="lg" c="brown.8">
              {b.name}
            </Text>
            {b.author && (
              <Text size="sm" c="dimmed">
                by {b.author}
              </Text>
            )}
          </Stack>
        ))}
        <Text size="sm" style={{ lineHeight: 1.6 }}>
          You&apos;ve been given an early look at {books.length === 1 ? "this book" : "these books"}, which
          {books.length === 1 ? " isn't" : " aren't"} listed for everyone yet. {books.length === 1 ? "It's" : "They're"}{" "}
          now unlocked in this browser: you&apos;ll find {books.length === 1 ? "it" : "them"} with the other
          supplements, {campaigns.length > 0 ? `${campaigns.length === 1 ? "its campaign" : "their campaigns"} under Historical forces, ` : ""}
          and under My armies, where you can remove {books.length === 1 ? "it" : "them"} again.
        </Text>
        <Group justify="flex-end" gap="sm">
          <Button variant="default" component={Link} href="/armies" onClick={acknowledgeUnlocked}>
            My armies
          </Button>
          <Button color="brown.7" onClick={acknowledgeUnlocked}>
            Continue
          </Button>
        </Group>
      </Stack>
    </Modal>
  );
}
