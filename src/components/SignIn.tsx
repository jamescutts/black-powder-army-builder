"use client";

import Link from "next/link";
import { useEffect, useState, useSyncExternalStore } from "react";
import { useRouter } from "next/navigation";
import { Alert, Anchor, Button, Paper, Stack, Text, TextInput, Title } from "@mantine/core";
import { IconArrowLeft, IconMail, IconMailCheck } from "@tabler/icons-react";
import { authClient, useSession } from "@/lib/authClient";
import { HERO } from "@/components/HomeView";

const noSubscribe = () => () => {};

/**
 * The sign-in page: the site's name over a card with an email field. Signing in is by a link sent to that address
 * (no passwords), and the first sign-in makes the account. Someone already signed in goes on to My account.
 */
export function SignIn() {
  const router = useRouter();
  const { data: session } = useSession();
  const [email, setEmail] = useState("");
  const [busy, setBusy] = useState(false);
  const [sentTo, setSentTo] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);
  // A link that failed (expired, or already used) comes back here with ?error=
  const linkError = useSyncExternalStore(
    noSubscribe,
    () => new URLSearchParams(window.location.search).has("error"),
    () => false
  );
  useEffect(() => {
    if (session) router.replace("/account");
  }, [session, router]);

  const [art, setArt] = useState(HERO.large);

  return (
    <div className="sign-in-page">
      {/* The home page's painting behind it all, darkened so the card stands out */}
      <img src={art} alt="" className="sign-in-art" onError={() => art !== HERO.small && setArt(HERO.small)} />
      <div className="sign-in-shade" aria-hidden />
      <Stack gap="lg" w="100%" maw={420} align="stretch" className="sign-in-body">
        <Link href="/" className="sign-in-brand">
          Army Builder
        </Link>

        <Paper withBorder radius="md" p="xl" shadow="sm">
          {sentTo ? (
            <Stack gap="md" align="center" ta="center">
              <IconMailCheck size={40} stroke={1.5} className="sign-in-sent-icon" aria-hidden />
              <Title order={2} fz="h3">
                Check your email
              </Title>
              <Text size="sm">
                We’ve sent a sign-in link to <strong>{sentTo}</strong>. It works once, for the next 15 minutes. You can
                close this page.
              </Text>
              <Anchor component="button" type="button" size="sm" c="brown.7" onClick={() => setSentTo(null)}>
                Use a different address
              </Anchor>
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
                  errorCallbackURL: "/sign-in",
                });
                setBusy(false);
                if (error) setError(error.message ?? "Couldn’t send the link. Please try again.");
                else setSentTo(email.trim());
              }}
            >
              <Stack gap="md">
                <Stack gap={4} ta="center">
                  <Title order={1} fz="h2">
                    Sign in
                  </Title>
                  <Text size="sm" c="dimmed">
                    Keep your armies and private previews on every device you use.
                  </Text>
                </Stack>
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
                  autoFocus
                  required
                  size="md"
                  value={email}
                  onChange={(e) => setEmail(e.currentTarget.value)}
                  leftSection={<IconMail size={18} />}
                />
                <Button type="submit" color="brown" size="md" fullWidth loading={busy}>
                  Email me a sign-in link
                </Button>
                <Text size="xs" c="dimmed" ta="center">
                  No password needed. New here? Signing in makes your account, and adds the armies already in this
                  browser to it.
                </Text>
              </Stack>
            </form>
          )}
        </Paper>

        <Anchor component={Link} href="/" size="sm" ta="center" className="sign-in-back">
          <IconArrowLeft size={14} style={{ verticalAlign: "-2px" }} /> Back to Army Builder
        </Anchor>
      </Stack>
      <a href={HERO.page} className="sign-in-credit" target="_blank" rel="noopener noreferrer">
        Blücher Crossing the Rhine at Kaub, Wilhelm Camphausen · public domain
      </a>
    </div>
  );
}
