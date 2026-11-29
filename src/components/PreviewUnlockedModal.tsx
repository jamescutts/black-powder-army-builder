"use client";

import { Fragment } from "react";
import { Button, Divider, Group, Modal, Stack, Text } from "@mantine/core";
import { IconEye } from "@tabler/icons-react";
import { allSupplements } from "@/data";
import { acknowledgeUnlocked, useJustUnlocked } from "@/lib/preview";
import { PreviewBookRow } from "./PreviewBookRow";

/**
 * On My armies, says so when the link's preview code has just unlocked a private preview (lib/preview.ts): each book
 * as the previews card on that page shows it, with buttons to build from it and open its campaigns
 */
export function PreviewUnlockedModal() {
  const unlocked = useJustUnlocked();
  const books = allSupplements.filter((s) => s.preview && unlocked.includes(s.preview));

  return (
    <Modal
      opened={books.length > 0}
      onClose={acknowledgeUnlocked}
      centered
      size="lg"
      padding={0}
      title={
        <Group gap="xs" wrap="nowrap">
          <IconEye size={20} aria-hidden color="var(--mantine-color-green-6)" />
          <span>Preview unlocked</span>
        </Group>
      }
      classNames={{ header: "preview-modal-header", content: "preview-card preview-modal" }}
      styles={{ title: { fontWeight: 700, color: "var(--mantine-color-brown-8)" } }}
    >
      <Text size="sm" px="md" pb="md" style={{ lineHeight: 1.55 }}>
        You&apos;ve been given an early look at {books.length === 1 ? "this book" : "these books"}, not listed for
        everyone yet. {books.length === 1 ? "It's" : "They're"} now unlocked in this browser, and listed here under
        Private previews, where you can remove {books.length === 1 ? "it" : "them"} again.
      </Text>
      {books.map((b) => (
        <Fragment key={b.id}>
          <Divider className="preview-card-divider" />
          <PreviewBookRow book={b} onNavigate={acknowledgeUnlocked} />
        </Fragment>
      ))}
      <Divider className="preview-card-divider" />
      <Stack p="md">
        <Group justify="flex-end">
          <Button variant="default" onClick={acknowledgeUnlocked}>
            Continue
          </Button>
        </Group>
      </Stack>
    </Modal>
  );
}
