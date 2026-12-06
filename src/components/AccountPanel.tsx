"use client";

import { useState } from "react";
import { Alert, Button, Container, Paper, Stack, Text, TextInput, Title } from "@mantine/core";
import { IconLogout, IconMail, IconMailCheck } from "@tabler/icons-react";
import { authClient, signOut, useSession } from "@/lib/authClient";

/**
 * Sign in with a link sent to your email (no passwords), or, once signed in, who you are and signing out.
 * Following the link creates the account the first time, so there's no separate sign-up.
 */
export function AccountPanel() {
  const { data: session, isPending, refetch } = useSession();

  return (
    <Container size="xs" py="xl">
      <Paper withBorder radius="md" p="xl">
        {isPending ? (
          <Text c="dimmed">Checking whether you’re signed in…</Text>
        ) : session ? (
          <SignedIn email={session.user.email} onSignedOut={refetch} />
        ) : (
          <SignInForm />
        )}
      </Paper>
    </Container>
  );
}

function SignedIn({ email, onSignedOut }: { email: string; onSignedOut: () => void }) {
  const [busy, setBusy] = useState(false);
  return (
    <Stack>
      <Title order={2}>Your account</Title>
      <Text>
        Signed in as <strong>{email}</strong>.
      </Text>
      <Button
        variant="default"
        leftSection={<IconLogout size={16} />}
        loading={busy}
        onClick={async () => {
          setBusy(true);
          await signOut();
          setBusy(false);
          onSignedOut();
        }}
        style={{ alignSelf: "flex-start" }}
      >
        Sign out
      </Button>
    </Stack>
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

  if (sentTo) {
    return (
      <Stack>
        <Title order={2}>Check your email</Title>
        <Text>
          We’ve sent a sign-in link to <strong>{sentTo}</strong>. It works once, for the next 15 minutes.
        </Text>
        <Button variant="subtle" onClick={() => setSentTo(null)} style={{ alignSelf: "flex-start" }}>
          Use a different address
        </Button>
      </Stack>
    );
  }

  return (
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
        <Title order={2}>Sign in</Title>
        <Text c="dimmed">
          Enter your email and we’ll send you a link to sign in. There’s no password, and your first sign-in
          makes your account.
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
        <Button type="submit" loading={busy} leftSection={<IconMailCheck size={16} />} style={{ alignSelf: "flex-start" }}>
          Email me a sign-in link
        </Button>
      </Stack>
    </form>
  );
}
