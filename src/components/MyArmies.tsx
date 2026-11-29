"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { ActionIcon, Badge, Button, Card, CloseButton, Container, Group, Menu, Paper, SimpleGrid, Stack, Text, Title } from "@mantine/core";
import { IconArrowRight, IconCopy, IconDeviceDesktop, IconDots, IconEye, IconPlus, IconTrash } from "@tabler/icons-react";
import { allSupplements, getNation, getSupplement } from "@/data";
import { lockPreview, useUnlockedPreviews } from "@/lib/preview";
import { deleteList, duplicateList, listHref, listSaved, LISTS_CHANGED_EVENT, type SavedList } from "@/lib/storage";
import { rosterTotal, unitCount } from "@/lib/points";
import { ConfirmModal } from "@/components/ConfirmModal";
import { edited } from "@/lib/edited";

const plural = (n: number, one: string, many: string) => `${n} ${n === 1 ? one : many}`;

// Set once the "Saved in this browser only" note has been closed, so it stays closed in this browser
const SAVED_HERE_DISMISSED = "bp-saved-here-dismissed-at";

/**
 * Every army list saved in this browser, most recently changed first, to open, copy or delete. Lists live
 * only in this browser (lib/storage.ts), so the page says so first.
 */
export function MyArmies() {
  // Null until read from the browser after mount, so the server's page and the first render agree
  const [lists, setLists] = useState<SavedList[] | null>(null);
  const [deleting, setDeleting] = useState<SavedList | null>(null);
  // Null until read from the browser, so a note that's been closed doesn't flash up before it's hidden
  const [savedHereClosed, setSavedHereClosed] = useState<boolean | null>(null);

  useEffect(() => {
    try {
      setSavedHereClosed(!!localStorage.getItem(SAVED_HERE_DISMISSED));
    } catch {
      setSavedHereClosed(false);
    }
  }, []);

  const closeSavedHere = () => {
    setSavedHereClosed(true);
    try {
      localStorage.setItem(SAVED_HERE_DISMISSED, new Date().toISOString());
    } catch {
      // Storage unavailable: it stays closed until the page is next opened
    }
  };

  useEffect(() => {
    const refresh = () => setLists(listSaved());
    refresh();
    // Kept up to date when lists change here or in another tab
    window.addEventListener(LISTS_CHANGED_EVENT, refresh);
    window.addEventListener("storage", refresh);
    return () => {
      window.removeEventListener(LISTS_CHANGED_EVENT, refresh);
      window.removeEventListener("storage", refresh);
    };
  }, []);

  // Lists for armies this build doesn't show (such as community lists, when they're switched off) are
  // kept, just not listed
  const shown = (lists ?? []).flatMap((list) => {
    const nation = getNation(list.roster.nationId);
    const supplement = nation && getSupplement(nation.supplementId);
    return nation && supplement ? [{ list, nation, supplement }] : [];
  });

  return (
    <Container size="xl" py="lg">
      <ConfirmModal
        opened={!!deleting}
        title="Delete this list?"
        confirmLabel="Delete list"
        onConfirm={() => {
          if (deleting) deleteList(deleting.id);
          setDeleting(null);
        }}
        onCancel={() => setDeleting(null)}
      >
        This deletes {deleting?.roster.armyName.trim() || "this army"} from this browser. It can&apos;t be undone.
      </ConfirmModal>

      <Stack gap="lg">
        <Group justify="space-between" align="flex-end" gap="md">
          <Stack gap={4}>
            <Title order={1} className="army-title">
              My armies
            </Title>
            <Text size="sm" c="dimmed">
              Every army you&apos;ve built, most recently changed first.
            </Text>
          </Stack>
          <Button component={Link} href="/black-powder" color="brown" leftSection={<IconPlus size={16} />}>
            New army
          </Button>
        </Group>

        {savedHereClosed === false && (
          <Note icon={IconDeviceDesktop} kicker="Saved in this browser only" tone="amber" onClose={closeSavedHere}>
            <Text size="sm" style={{ lineHeight: 1.55 }}>
              Your armies are kept in this browser, on this device. They won&apos;t appear on your phone, another
              computer or another browser, and clearing this browser&apos;s history and site data deletes them. An
              installed copy of Army Builder keeps its own armies, separate from the browser&apos;s. To keep an army
              safe, print it or download it as a PDF.
            </Text>
          </Note>
        )}

        <UnlockedPreviews />

        {lists !== null && shown.length === 0 && (
          <Card withBorder radius="md" padding="xl">
            <Stack gap="sm" align="center" ta="center">
              <Text ff="heading" fw={600} fz="lg" c="brown.8">
                No saved armies yet
              </Text>
              <Text size="sm" c="dimmed" maw={420}>
                Armies save themselves as you build them, and appear here.
              </Text>
              <Button component={Link} href="/black-powder" color="brown" rightSection={<IconArrowRight size={16} />}>
                Start a Black Powder army
              </Button>
            </Stack>
          </Card>
        )}

        {shown.length > 0 && (
          <SimpleGrid cols={{ base: 1, sm: 2, lg: 3 }} spacing="md">
            {shown.map(({ list, nation, supplement }) => {
              const flag = nation.flagFile ?? nation.flagFiles?.[0];
              const name = list.roster.armyName.trim();
              const href = listHref(supplement.id, nation.id, list.id);
              return (
                <Card key={list.id} withBorder radius="md" padding="md" className="picker-card saved-list-card">
                  <Group justify="space-between" align="flex-start" wrap="nowrap" gap="sm">
                    <Group gap="sm" wrap="nowrap" align="flex-start" style={{ minWidth: 0 }}>
                      {flag && (
                        <span className="army-flag saved-list-flag">
                          <img src={flag} alt="" />
                        </span>
                      )}
                      <Stack gap={2} style={{ minWidth: 0 }}>
                        {/* The card's link: it covers the whole card (see .saved-list-link) */}
                        <Link href={href} className="saved-list-link">
                          <Text ff="heading" fw={600} fz="lg" lh={1.25} c={name ? "brown.8" : "dimmed"} truncate>
                            {name || "Unnamed army"}
                          </Text>
                        </Link>
                        <Text size="sm" lh={1.35}>
                          {nation.name}
                        </Text>
                        <Text size="xs" c="dimmed">
                          {supplement.name}
                        </Text>
                      </Stack>
                    </Group>
                    <Menu position="bottom-end" shadow="md" width={180}>
                      <Menu.Target>
                        <ActionIcon variant="subtle" color="gray" className="saved-list-menu" aria-label={`Options for ${name || "this army"}`}>
                          <IconDots size={18} />
                        </ActionIcon>
                      </Menu.Target>
                      <Menu.Dropdown>
                        <Menu.Item leftSection={<IconCopy size={16} />} onClick={() => duplicateList(list.id)}>
                          Duplicate
                        </Menu.Item>
                        <Menu.Item color="red" leftSection={<IconTrash size={16} />} onClick={() => setDeleting(list)}>
                          Delete
                        </Menu.Item>
                      </Menu.Dropdown>
                    </Menu>
                  </Group>

                  <Group justify="space-between" align="center" mt="md" gap="xs">
                    <Text size="xs" c="dimmed">
                      {plural(unitCount(list.roster), "unit", "units")} ·{" "}
                      {plural(list.roster.brigadeInstances.length, "brigade", "brigades")} · {edited(list.updatedAt)}
                    </Text>
                    <Badge color="brown" variant="filled" size="lg">
                      {rosterTotal(nation, list.roster)} pts
                    </Badge>
                  </Group>
                </Card>
              );
            })}
          </SimpleGrid>
        )}
      </Stack>
    </Container>
  );
}

/**
 * The private previews unlocked in this browser (lib/preview.ts), each a way back to its book and a way to lock it
 * again; nothing when there are none, which is so for almost everyone
 */
function UnlockedPreviews() {
  const unlocked = useUnlockedPreviews();
  const books = allSupplements.filter((s) => s.preview && unlocked?.has(s.preview));
  if (books.length === 0) return null;
  return (
    <Note icon={IconEye} kicker="Private previews" tone="green" className="preview-note">
      <Stack gap="xs">
        <Text size="sm" style={{ lineHeight: 1.55 }}>
          You&apos;ve been given an early look at {books.length === 1 ? "this book" : "these books"}, which aren&apos;t
          listed for everyone yet. They show here in this browser only.
        </Text>
        {books.map((b) => (
          <Group key={b.id} gap="sm" wrap="wrap">
            <Text size="sm" fw={600} fs="italic" c="brown.8">
              {b.name}
            </Text>
            <Button component={Link} href={`/black-powder/${b.id}`} size="compact-sm" color="brown.7" rightSection={<IconArrowRight size={14} />}>
              Open
            </Button>
            <Button size="compact-sm" variant="subtle" color="gray" onClick={() => lockPreview(b.preview!)}>
              Remove
            </Button>
          </Group>
        ))}
      </Stack>
    </Note>
  );
}

/**
 * A note on the page, styled as the builder's others (a historical force's origin, a campaign built from several
 * books): a rule down its left side, an icon, a small capitalised heading, then what it says, in its tone's colour
 */
function Note({
  icon: Icon,
  kicker,
  tone,
  onClose,
  className,
  children,
}: {
  icon: typeof IconEye;
  kicker: string;
  /** Amber for a caution (armies kept in this browser only), green for previews; slate blue when left out */
  tone?: "amber" | "green";
  /** Makes the note closable, with a cross at its top right */
  onClose?: () => void;
  className?: string;
  children: React.ReactNode;
}) {
  return (
    <Paper withBorder radius="md" p="md" data-tone={tone} className={`force-origin${className ? ` ${className}` : ""}`}>
      <Group gap="sm" align="flex-start" wrap="nowrap">
        <Icon size={20} aria-hidden className="force-origin-icon" />
        <Stack gap={4} style={{ minWidth: 0, flex: 1 }}>
          <Text size="xs" tt="uppercase" fw={600} c="dimmed" lts={0.5}>
            {kicker}
          </Text>
          {children}
        </Stack>
        {onClose && <CloseButton size="sm" onClick={onClose} aria-label={`Close: ${kicker}`} className="note-close" />}
      </Group>
    </Paper>
  );
}
