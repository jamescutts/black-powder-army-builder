"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { Badge, Button, Card, Group, SimpleGrid, Stack, Text } from "@mantine/core";
import { IconArrowRight, IconCloudCheck, IconCloudOff, IconLoader2, IconLockOpen, IconSwords } from "@tabler/icons-react";
import { allSupplements, getNation, getSupplement } from "@/data";
import { useSyncStatus } from "@/lib/cloudSync";
import { useUnlockedPreviews } from "@/lib/preview";
import { listHref, listSaved, LISTS_CHANGED_EVENT, type SavedList } from "@/lib/storage";
import { rosterTotal } from "@/lib/points";
import { edited } from "@/lib/edited";
import { ListSyncIcon } from "@/components/CloudSync";
import { AccountSection } from "./AccountShell";

const LATEST = 4;

/** My account's first page: the armies saved to it (how many, whether they're up to date there, the latest few) and its unlocked content */
export function AccountOverview() {
  const status = useSyncStatus();
  const unlocked = useUnlockedPreviews();
  const [lists, setLists] = useState<SavedList[] | null>(null);
  useEffect(() => {
    const refresh = () => setLists(listSaved());
    refresh();
    window.addEventListener(LISTS_CHANGED_EVENT, refresh);
    return () => window.removeEventListener(LISTS_CHANGED_EVENT, refresh);
  }, []);

  // Armies of lists this build has, and of previews unlocked (as My armies shows them)
  const shown = (lists ?? []).flatMap((list) => {
    const nation = getNation(list.roster.nationId);
    const supplement = nation && getSupplement(nation.supplementId);
    if (!nation || !supplement || (supplement.preview && !unlocked?.has(supplement.preview))) return [];
    return [{ list, nation, supplement }];
  });
  const books = allSupplements.filter((s) => s.preview && unlocked?.has(s.preview));

  const [SyncIcon, syncLine, syncState] =
    status === "syncing"
      ? [IconLoader2, "Saving to your account…", "syncing"]
      : status === "offline"
        ? [IconCloudOff, "You’re offline: changes save to your account when you’re back online.", "offline"]
        : status === "error"
          ? [IconCloudOff, "Couldn’t reach your account just now; it’ll try again.", "error"]
          : [IconCloudCheck, "All saved to your account, and kept in step on every device you sign in on.", "synced"];

  return (
    <AccountSection title="Overview">
      <SimpleGrid cols={{ base: 1, sm: 2 }} spacing="md">
        <Stat icon={IconSwords} value={lists === null ? "–" : shown.length} label={shown.length === 1 ? "army" : "armies"} />
        <Stat icon={IconLockOpen} value={unlocked ? books.length : "–"} label={books.length === 1 ? "preview unlocked" : "previews unlocked"} />
      </SimpleGrid>

      <Card withBorder radius="md" padding="lg">
        <Stack gap="md">
          <Group justify="space-between" align="flex-start" gap="md">
            <Stack gap={2}>
              <Text ff="heading" fw={600} fz="lg" c="brown.8">
                Your armies
              </Text>
              <Group gap={6} wrap="nowrap">
                <span className="list-sync-icon" data-state={syncState} aria-hidden>
                  <SyncIcon size={16} className={syncState === "syncing" ? "list-sync-spin" : undefined} />
                </span>
                <Text size="sm" c="dimmed">
                  {syncLine}
                </Text>
              </Group>
            </Stack>
            <Button component={Link} href="/armies" color="brown" variant="light" rightSection={<IconArrowRight size={16} />}>
              My armies
            </Button>
          </Group>

          {lists !== null && shown.length === 0 && (
            <Text size="sm" c="dimmed">
              No armies yet. They save themselves as you build them, here and to your account.
            </Text>
          )}
          {shown.length > 0 && (
            <div className="account-armies">
              {shown.slice(0, LATEST).map(({ list, nation, supplement }) => {
                const flag = nation.flagFile ?? nation.flagFiles?.[0];
                const name = list.roster.armyName.trim();
                return (
                  <Link key={list.id} href={listHref(supplement.id, nation.id, list.id)} className="account-army">
                    {flag ? (
                      <span className="army-flag account-army-flag">
                        {/* eslint-disable-next-line @next/next/no-img-element */}
                        <img src={flag} alt="" />
                      </span>
                    ) : (
                      <span className="account-army-flag" />
                    )}
                    <span className="account-army-text">
                      <Text ff="heading" fw={600} lh={1.25} c={name ? "brown.8" : "dimmed"} truncate>
                        {name || "Unnamed army"}
                      </Text>
                      <Text size="xs" c="dimmed" truncate>
                        {nation.name} · {edited(list.updatedAt)}
                      </Text>
                    </span>
                    <ListSyncIcon list={list} />
                    <Badge color="brown" variant="light">
                      {rosterTotal(nation, list.roster)} pts
                    </Badge>
                  </Link>
                );
              })}
              {shown.length > LATEST && (
                <Link href="/armies" className="account-army account-army-more">
                  and {shown.length - LATEST} more on My armies
                  <IconArrowRight size={14} aria-hidden />
                </Link>
              )}
            </div>
          )}
        </Stack>
      </Card>

      <Card withBorder radius="md" padding="lg">
        <Group justify="space-between" align="flex-start" gap="md">
          <Stack gap={4} style={{ minWidth: 0, flex: 1 }}>
            <Text ff="heading" fw={600} fz="lg" c="brown.8">
              Unlocked content
            </Text>
            <Text size="sm" c="dimmed">
              {books.length === 0
                ? "Nothing unlocked yet. Open a preview link while you’re signed in and it’s kept in your account."
                : books.map((b) => b.name).join(", ")}
            </Text>
          </Stack>
          <Button component={Link} href="/account/unlocked" color="brown" variant="light" rightSection={<IconArrowRight size={16} />}>
            View
          </Button>
        </Group>
      </Card>
    </AccountSection>
  );
}

function Stat({ icon: Icon, value, label }: { icon: typeof IconSwords; value: number | string; label: string }) {
  return (
    <Card withBorder radius="md" padding="lg">
      <Group gap="md" wrap="nowrap">
        <span className="account-stat-icon" aria-hidden>
          <Icon size={22} />
        </span>
        <Stack gap={0}>
          <Text ff="heading" fw={700} fz={28} lh={1.1} c="brown.8">
            {value}
          </Text>
          <Text size="sm" c="dimmed">
            {label}
          </Text>
        </Stack>
      </Group>
    </Card>
  );
}
