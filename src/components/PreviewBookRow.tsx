"use client";

import Link from "next/link";
import { Button, Group, Stack, Text } from "@mantine/core";
import { IconArrowRight, IconBook2 } from "@tabler/icons-react";
import { getNationsForSupplement, supplementHref } from "@/data";
import { everyCampaign } from "@/data/battles";
import type { Supplement } from "@/data/types";
import { campaignHref } from "@/lib/forces";
import { CommunityBadge } from "./CommunityBadge";

const plural = (n: number, one: string, many: string) => `${n} ${n === 1 ? one : many}`;

/**
 * A book in private preview, as My armies' previews card and the modal that says one's been unlocked both show it:
 * its name and author, its army lists, and buttons to build from it and to open the historical campaigns written
 * from it. `onNavigate` runs as a button is followed (the modal closes); `onRemove` adds a button to lock it again.
 */
export function PreviewBookRow({
  book,
  onNavigate,
  onRemove,
}: {
  book: Supplement;
  onNavigate?: () => void;
  onRemove?: () => void;
}) {
  const lists = getNationsForSupplement(book.id).length;
  // The historical campaigns written from it (Egypt and Syria, from Blood in the Sands)
  const campaigns = everyCampaign.filter((c) => c.supplements?.includes(book.id));
  return (
    <Group justify="space-between" align="center" gap="sm" p="md" wrap="wrap">
      <Stack gap={2} style={{ minWidth: 0 }}>
        <Group gap="xs" align="center" wrap="wrap">
          <Text ff="heading" fw={600} fz="lg" c="brown.8" lh={1.25}>
            {book.name}
          </Text>
          {book.community && <CommunityBadge size="xs" />}
        </Group>
        <Text size="xs" c="dimmed">
          {[book.author && `by ${book.author}`, plural(lists, "army list", "army lists")].filter(Boolean).join(" · ")}
        </Text>
      </Stack>
      <Group gap="xs" wrap="wrap">
        <Button
          component={Link}
          href={supplementHref(book)}
          onClick={onNavigate}
          size="xs"
          color="brown.7"
          rightSection={<IconArrowRight size={14} aria-hidden />}
        >
          Build an army
        </Button>
        {campaigns.map((c) => (
          <Button
            key={c.id}
            component={Link}
            href={campaignHref(c.id)}
            onClick={onNavigate}
            size="xs"
            variant="default"
            leftSection={<IconBook2 size={14} aria-hidden />}
          >
            {c.name}
          </Button>
        ))}
        {onRemove && (
          <Button size="xs" variant="subtle" color="gray" onClick={onRemove}>
            Remove
          </Button>
        )}
      </Group>
    </Group>
  );
}
