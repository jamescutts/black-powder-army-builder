"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import { Button, Card, Container, Group, Stack, Text, Title } from "@mantine/core";
import { IconArrowRight, IconCloudCheck, IconCloudOff, IconCloudUp, IconLogout } from "@tabler/icons-react";
import { signOut, useSession } from "@/lib/authClient";
import { useSyncStatus } from "@/lib/cloudSync";
import { listSaved, LISTS_CHANGED_EVENT } from "@/lib/storage";
import { UnlockedPreviews } from "@/components/MyArmies";

/**
 * My account, laid out as My armies: who's signed in, and what's kept in their account: the armies and any private
 * previews unlocked. Signed out, it goes to the sign-in page (components/SignIn.tsx).
 */
export function AccountPanel() {
  const router = useRouter();
  const { data: session, isPending, refetch } = useSession();
  const [busy, setBusy] = useState(false);
  // Signed out (or just signed out here): signing in is a page of its own
  useEffect(() => {
    if (!isPending && !session) router.replace("/sign-in");
  }, [isPending, session, router]);

  return (
    <Container size="xl" py="lg">
      <Stack gap="lg">
        <Group justify="space-between" align="flex-end" gap="md">
          <Stack gap={4}>
            <Title order={1} className="army-title">
              My account
            </Title>
            <Text size="sm" c="dimmed">
              {session ? <>Signed in as <strong>{session.user.email}</strong>.</> : "Checking whether you’re signed in…"}
            </Text>
          </Stack>
          {session && (
            <Button
              variant="default"
              leftSection={<IconLogout size={16} />}
              loading={busy}
              onClick={async () => {
                setBusy(true);
                await signOut();
                setBusy(false);
                refetch();
              }}
            >
              Sign out
            </Button>
          )}
        </Group>

        {session && (
          <>
            <ArmiesSummary />
            <UnlockedPreviews />
          </>
        )}
      </Stack>
    </Container>
  );
}

/** How many armies are in the account, whether they're all up to date there, and the way to them */
function ArmiesSummary() {
  const status = useSyncStatus();
  const [count, setCount] = useState<number | null>(null);
  useEffect(() => {
    const refresh = () => setCount(listSaved().length);
    refresh();
    window.addEventListener(LISTS_CHANGED_EVENT, refresh);
    return () => window.removeEventListener(LISTS_CHANGED_EVENT, refresh);
  }, []);

  const [Icon, line, state] =
    status === "syncing"
      ? [IconCloudUp, "Saving to your account…", "syncing"]
      : status === "offline"
        ? [IconCloudOff, "You’re offline: changes will save to your account when you’re back online.", "offline"]
        : status === "error"
          ? [IconCloudOff, "Couldn’t reach your account just now; it’ll try again.", "error"]
          : [IconCloudCheck, "Saved to your account, and kept in step on every device you sign in on.", "synced"];

  return (
    <Card withBorder radius="md" padding="md">
      <Group justify="space-between" align="center" gap="md">
        <Group gap="sm" wrap="nowrap" align="flex-start" style={{ minWidth: 0 }}>
          <span className="list-sync-icon" data-state={state} aria-hidden style={{ marginTop: 2 }}>
            <Icon size={20} />
          </span>
          <Stack gap={2} style={{ minWidth: 0 }}>
            <Text ff="heading" fw={600} fz="lg" c="brown.8">
              {count === null ? "Your armies" : count === 1 ? "1 army" : `${count} armies`}
            </Text>
            <Text size="sm" c="dimmed">
              {line}
            </Text>
          </Stack>
        </Group>
        <Button component={Link} href="/armies" color="brown" variant="light" rightSection={<IconArrowRight size={16} />}>
          My armies
        </Button>
      </Group>
    </Card>
  );
}
