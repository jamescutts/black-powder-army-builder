"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { Alert, Button, Card, Container, Group, Stack, Text, TextInput, Title } from "@mantine/core";
import { IconArrowRight, IconCloudCheck, IconCloudOff, IconCloudUp, IconLogout, IconMail, IconMailCheck } from "@tabler/icons-react";
import { authClient, signOut, useSession } from "@/lib/authClient";
import { useSyncStatus } from "@/lib/cloudSync";
import { listSaved, LISTS_CHANGED_EVENT } from "@/lib/storage";
import { UnlockedPreviews } from "@/components/MyArmies";

/**
 * My account, laid out as My armies: the page title, then either signing in with a link sent to your email (no
 * passwords; the first sign-in makes the account), or, once signed in, what's kept in the account: the armies and
 * any private previews unlocked.
 */
export function AccountPanel() {
  const { data: session, isPending, refetch } = useSession();
  const [busy, setBusy] = useState(false);

  return (
    <Container size="xl" py="lg">
      <Stack gap="lg">
        <Group justify="space-between" align="flex-end" gap="md">
          <Stack gap={4}>
            <Title order={1} className="army-title">
              My account
            </Title>
            <Text size="sm" c="dimmed">
              {isPending
                ? "Checking whether you’re signed in…"
                : session
                  ? <>Signed in as <strong>{session.user.email}</strong>.</>
                  : "Sign in to keep your armies and private previews in your account, on every device you sign in on."}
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

        {!isPending && !session && <SignInForm />}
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

function SignInForm() {
  const [email, setEmail] = useState("");
  const [busy, setBusy] = useState(false);
  const [sentTo, setSentTo] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);

  // A link that failed (expired, or already used) comes back here with ?error=
  const linkError =
    typeof window !== "undefined" ? new URLSearchParams(window.location.search).get("error") : null;

  return (
    <Card withBorder radius="md" padding="xl" maw={520}>
      {sentTo ? (
        <Stack>
          <Text ff="heading" fw={600} fz="lg" c="brown.8">
            Check your email
          </Text>
          <Text size="sm">
            We’ve sent a sign-in link to <strong>{sentTo}</strong>. It works once, for the next 15 minutes.
          </Text>
          <Button variant="subtle" color="brown" onClick={() => setSentTo(null)} style={{ alignSelf: "flex-start" }}>
            Use a different address
          </Button>
        </Stack>
      ) : (
        <form
          onSubmit={async (e) => {
            e.preventDefault();
            setBusy(true);
            setError(null);
            const { error } = await authClient.signIn.magicLink({
              email: email.trim(),
              callbackURL: "/account",
              errorCallbackURL: "/account",
            });
            setBusy(false);
            if (error) setError(error.message ?? "Couldn't send the link. Please try again.");
            else setSentTo(email.trim());
          }}
        >
          <Stack>
            <Text ff="heading" fw={600} fz="lg" c="brown.8">
              Sign in
            </Text>
            <Text size="sm" c="dimmed">
              Enter your email and we’ll send you a link to sign in. There’s no password, and your first sign-in makes
              your account. Armies already in this browser are added to it.
            </Text>
            {linkError && !error && (
              <Alert color="red" variant="light">
                That sign-in link has expired or was already used. Ask for a new one below.
              </Alert>
            )}
            {error && (
              <Alert color="red" variant="light">
                {error}
              </Alert>
            )}
            <TextInput
              type="email"
              label="Email"
              placeholder="you@example.com"
              autoComplete="email"
              required
              value={email}
              onChange={(e) => setEmail(e.currentTarget.value)}
              leftSection={<IconMail size={16} />}
            />
            <Button type="submit" color="brown" loading={busy} leftSection={<IconMailCheck size={16} />} style={{ alignSelf: "flex-start" }}>
              Email me a sign-in link
            </Button>
          </Stack>
        </form>
      )}
    </Card>
  );
}
