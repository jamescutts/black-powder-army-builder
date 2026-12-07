"use client";

import Link from "next/link";
import { Fragment, useEffect, useState, useSyncExternalStore } from "react";
import {
  ActionIcon,
  Badge,
  Button,
  Card,
  CloseButton,
  Container,
  Divider,
  Group,
  Menu,
  Paper,
  SegmentedControl,
  SimpleGrid,
  Stack,
  Text,
  Title,
} from "@mantine/core";
import { IconArrowRight, IconChevronDown, IconCopy, IconDeviceDesktop, IconDots, IconEye, IconPlus, IconTrash } from "@tabler/icons-react";
import { allSupplements, getNation, getSupplement, rulesetIdOf, supplementsFor, termsFor } from "@/data";
import { RULESETS } from "@/data/rulesets";
import { PreviewBookRow } from "./PreviewBookRow";
import { PreviewUnlockedModal } from "./PreviewUnlockedModal";
import { useUnlockedPreviews } from "@/lib/preview";
import { deleteList, duplicateList, listHref, listSaved, LISTS_CHANGED_EVENT, type SavedList } from "@/lib/storage";
import { rosterTotal, unitCount } from "@/lib/points";
import { ConfirmModal } from "@/components/ConfirmModal";
import { edited } from "@/lib/edited";
import { ListSyncIcon } from "@/components/CloudSync";
import { useSyncStatus } from "@/lib/cloudSync";

const plural = (n: number, one: string, many: string) => `${n} ${n === 1 ? one : many}`;

// The rule sets with army lists to build: not one whose books are all still to come
const BUILDABLE = RULESETS.filter((r) => supplementsFor(r.id).length > 0);

// Set once the "Saved in this browser only" note has been closed, so it stays closed in this browser
const SAVED_HERE_DISMISSED = "bp-saved-here-dismissed-at";
const savedHereListeners = new Set<() => void>();
// Closed for good, or just for this page load when storage can't be written
let savedHereClosedHere = false;

function subscribeSavedHere(listener: () => void) {
  savedHereListeners.add(listener);
  return () => savedHereListeners.delete(listener);
}

function savedHereSnapshot(): boolean {
  try {
    return savedHereClosedHere || !!localStorage.getItem(SAVED_HERE_DISMISSED);
  } catch {
    return savedHereClosedHere;
  }
}

function closeSavedHere() {
  savedHereClosedHere = true;
  try {
    localStorage.setItem(SAVED_HERE_DISMISSED, new Date().toISOString());
  } catch {
    // Storage unavailable: it stays closed until the page is next opened
  }
  savedHereListeners.forEach((l) => l());
}

/**
 * Every army list saved in this browser, most recently changed first, to open, copy or delete. Lists live
 * only in this browser (lib/storage.ts), so the page says so first.
 */
export function MyArmies() {
  // Null until read from the browser after mount, so the server's page and the first render agree
  const [lists, setLists] = useState<SavedList[] | null>(null);
  const [deleting, setDeleting] = useState<SavedList | null>(null);
  // The rule set the grid is narrowed to, or "all"
  const [rulesetFilter, setRulesetFilter] = useState("all");
  // Null on the server and while the page hydrates, so a note that's been closed doesn't flash up before it's hidden
  const savedHereClosed = useSyncExternalStore(subscribeSavedHere, savedHereSnapshot, () => null);
  // On (someone's signed in), the armies are in their account too (lib/cloudSync.ts)
  const inAccount = useSyncStatus() !== "off";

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

  // Lists for armies this build doesn't have (an archived list's), or of a private preview this browser hasn't
  // unlocked (or has locked again), are kept, just not listed
  const unlocked = useUnlockedPreviews();
  const shown = (lists ?? []).flatMap((list) => {
    const nation = getNation(list.roster.nationId);
    const supplement = nation && getSupplement(nation.supplementId);
    if (supplement?.preview && !unlocked?.has(supplement.preview)) return [];
    return nation && supplement ? [{ list, nation, supplement, ruleset: rulesetIdOf(supplement) }] : [];
  });
  // The rule sets the saved armies are for, in the site's order: the filter is only offered for two or more
  const savedRulesets = RULESETS.filter((r) => shown.some((s) => s.ruleset === r.id));
  // A filter left on a rule set with no armies (its last one deleted) shows them all again
  const filter = savedRulesets.some((r) => r.id === rulesetFilter) ? rulesetFilter : "all";
  const filtered = filter === "all" ? shown : shown.filter((s) => s.ruleset === filter);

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
        This deletes {deleting?.roster.armyName.trim() || "this army"} from this browser
        {inAccount && " and your account"}. It can&apos;t be undone.
      </ConfirmModal>

      <Stack gap="lg">
        <Group justify="space-between" align="flex-end" gap="md">
          <Stack gap={4}>
            <Title order={1} className="army-title">
              My armies
            </Title>
            <Text size="sm" c="dimmed">
              Every army you&apos;ve built, most recently changed first.
              {inAccount && " Saved to your account too, so they’re on every device you sign in on."}
            </Text>
          </Stack>
          <Menu position="bottom-end" shadow="md" width={200}>
            <Menu.Target>
              <Button color="brown" leftSection={<IconPlus size={16} />} rightSection={<IconChevronDown size={16} />}>
                New army
              </Button>
            </Menu.Target>
            <Menu.Dropdown>
              <Menu.Label>Choose a rule set</Menu.Label>
              {BUILDABLE.map((r) => (
                <Menu.Item key={r.id} component={Link} href={r.href}>
                  {r.name}
                </Menu.Item>
              ))}
            </Menu.Dropdown>
          </Menu>
        </Group>

        {savedHereClosed === false && !inAccount && (
          <Note icon={IconDeviceDesktop} kicker="Saved in this browser only" tone="amber" onClose={closeSavedHere}>
            <Text size="sm" style={{ lineHeight: 1.55 }}>
              Your armies are kept in this browser, on this device. They won&apos;t appear on your phone, another
              computer or another browser, and clearing this browser&apos;s history and site data deletes them. An
              installed copy of Army Builder keeps its own armies, separate from the browser&apos;s.{" "}
              <Link href="/sign-in">Sign in</Link> to save them to your account as well, and see them wherever you
              sign in.
            </Text>
          </Note>
        )}

        {/* Signed in, they're on My account instead */}
        {!inAccount && <UnlockedPreviews />}
        <PreviewUnlockedModal />

        {lists !== null && shown.length === 0 && (
          <Card withBorder radius="md" padding="xl">
            <Stack gap="sm" align="center" ta="center">
              <Text ff="heading" fw={600} fz="lg" c="brown.8">
                No saved armies yet
              </Text>
              <Text size="sm" c="dimmed" maw={420}>
                Armies save themselves as you build them, and appear here.
              </Text>
              <Group gap="sm" justify="center">
                {BUILDABLE.map((r) => (
                  <Button key={r.id} component={Link} href={r.href} color="brown" rightSection={<IconArrowRight size={16} />}>
                    Start a {r.name} army
                  </Button>
                ))}
              </Group>
            </Stack>
          </Card>
        )}

        {savedRulesets.length > 1 && (
          <SegmentedControl
            value={filter}
            onChange={setRulesetFilter}
            color="brown"
            aria-label="Show armies for"
            style={{ alignSelf: "flex-start" }}
            data={[{ value: "all", label: "All" }, ...savedRulesets.map((r) => ({ value: r.id, label: r.name }))]}
          />
        )}

        {filtered.length > 0 && (
          <SimpleGrid cols={{ base: 1, sm: 2, lg: 3 }} spacing="md">
            {filtered.map(({ list, nation, supplement, ruleset }) => {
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
                          {/* The rule set too, once there's more than one to tell apart */}
                          {savedRulesets.length > 1 && `${RULESETS.find((r) => r.id === ruleset)?.name} · `}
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
                      {plural(list.roster.brigadeInstances.length, termsFor(nation).brigade, termsFor(nation).brigades)} · {edited(list.updatedAt)}
                    </Text>
                    <Group gap={6} wrap="nowrap">
                      <ListSyncIcon list={list} size={16} badge showLocal />
                      <Badge color="brown" variant="filled" size="lg">
                        {rosterTotal(nation, list.roster)} pts
                      </Badge>
                    </Group>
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
 * The private previews unlocked in this browser (lib/preview.ts): a card with a green rule, a row for each book,
 * divided, with buttons to build from it, to open the historical campaigns written from it, and to lock it again.
 * Nothing when there are none, which is so for almost everyone.
 */
export function UnlockedPreviews() {
  const unlocked = useUnlockedPreviews();
  const inAccount = useSyncStatus() !== "off";
  const books = allSupplements.filter((s) => s.preview && unlocked?.has(s.preview));
  if (books.length === 0) return null;
  return (
    <Card withBorder radius="md" padding={0} className="preview-card" component="section" aria-labelledby="private-previews">
      <Group gap="sm" p="md" wrap="nowrap" align="flex-start">
        <IconEye size={20} aria-hidden className="preview-card-icon" />
        <Stack gap={2} style={{ minWidth: 0 }}>
          <Text size="xs" tt="uppercase" fw={600} c="dimmed" lts={0.5} id="private-previews">
            Private previews
          </Text>
          <Text size="sm" style={{ lineHeight: 1.55 }}>
            You&apos;ve been given an early look at {books.length === 1 ? "this book" : "these books"}, not listed for
            everyone yet.{" "}
            {inAccount
              ? `${books.length === 1 ? "It’s" : "They’re"} saved to your account, so ${books.length === 1 ? "it shows" : "they show"} wherever you sign in.`
              : `${books.length === 1 ? "It shows" : "They show"} in this browser only.`}
          </Text>
        </Stack>
      </Group>
      {books.map((b) => (
        <Fragment key={b.id}>
          <Divider className="preview-card-divider" />
          <PreviewBookRow book={b} />
        </Fragment>
      ))}
    </Card>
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
