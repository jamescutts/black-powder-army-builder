"use client";

import { useState } from "react";
import { Alert, Button, Card, Group, Stack, Text, TextInput } from "@mantine/core";
import { IconKey } from "@tabler/icons-react";
import { allSupplements } from "@/data";
import { unlockWithCode, useUnlockedPreviews } from "@/lib/preview";
import { UnlockedPreviews } from "@/components/MyArmies";
import { AccountSection } from "./AccountShell";

/** The private previews unlocked in the account, and a box to unlock one with its code */
export function AccountUnlocked() {
  const unlocked = useUnlockedPreviews();
  const any = allSupplements.some((s) => s.preview && unlocked?.has(s.preview));
  return (
    <AccountSection
      title="Unlocked content"
      intro="Private previews of books not listed for everyone yet. Unlocked ones are saved to your account, so they open on every device you sign in on."
    >
      <CodeForm />
      {unlocked && !any ? (
        <Card withBorder radius="md" padding="lg">
          <Text size="sm" c="dimmed">
            Nothing unlocked yet. If you’ve been given a preview code or link, enter the code above, or open the link
            while you’re signed in.
          </Text>
        </Card>
      ) : (
        <UnlockedPreviews />
      )}
    </AccountSection>
  );
}

/** Enter a preview's code to unlock it */
function CodeForm() {
  const [code, setCode] = useState("");
  const [busy, setBusy] = useState(false);
  const [result, setResult] = useState<{ ok: boolean; text: string } | null>(null);

  return (
    <Card withBorder radius="md" padding="lg">
      <form
        onSubmit={async (e) => {
          e.preventDefault();
          setBusy(true);
          const unlocked = await unlockWithCode(code);
          setBusy(false);
          if (!unlocked) {
            setResult({ ok: false, text: "That code doesn’t unlock anything. Check it and try again." });
            return;
          }
          const book = allSupplements.find((s) => s.preview === unlocked.id);
          const name = book?.name ?? "That preview";
          setResult({ ok: true, text: unlocked.already ? `${name} is already unlocked.` : `${name} is unlocked.` });
          setCode("");
        }}
      >
        <Stack gap="sm">
          <Text ff="heading" fw={600} fz="lg" c="brown.8">
            Have a code?
          </Text>
          <Group gap="sm" align="flex-end" wrap="nowrap">
            <TextInput
              label="Preview code"
              placeholder="Enter your code"
              autoComplete="off"
              spellCheck={false}
              leftSection={<IconKey size={16} />}
              value={code}
              onChange={(e) => {
                setCode(e.currentTarget.value);
                setResult(null);
              }}
              style={{ flex: 1, maxWidth: 360 }}
            />
            <Button type="submit" color="brown" loading={busy} disabled={!code.trim()}>
              Unlock
            </Button>
          </Group>
          {result && (
            <Alert color={result.ok ? "green" : "red"} variant="light" py="xs">
              {result.text}
            </Alert>
          )}
        </Stack>
      </form>
    </Card>
  );
}
