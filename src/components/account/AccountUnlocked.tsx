"use client";

import { useState } from "react";
import { Alert, Button, Card, Group, Modal, Stack, Text, TextInput } from "@mantine/core";
import { IconKey } from "@tabler/icons-react";
import { allSupplements } from "@/data";
import { unlockWithCode, useUnlockedPreviews } from "@/lib/preview";
import { UnlockedPreviews } from "@/components/MyArmies";
import { AccountSection } from "./AccountShell";

/** The private previews unlocked in the account, with a button across from the title to unlock one by its code */
export function AccountUnlocked() {
  const unlocked = useUnlockedPreviews();
  const [entering, setEntering] = useState(false);
  const any = allSupplements.some((s) => s.preview && unlocked?.has(s.preview));
  return (
    <AccountSection
      title="Unlocked content"
      intro="Private previews of books not listed for everyone yet. Unlocked ones are saved to your account, so they open on every device you sign in on."
      action={
        <Button color="brown" leftSection={<IconKey size={16} />} onClick={() => setEntering(true)} style={{ flex: "none" }}>
          Enter a code
        </Button>
      }
    >
      <CodeModal opened={entering} onClose={() => setEntering(false)} />
      {unlocked && !any ? (
        <Card withBorder radius="md" padding="lg">
          <Text size="sm" c="dimmed">
            Nothing unlocked yet. If you’ve been given a preview code, enter it with the button above, or open your
            preview link while you’re signed in.
          </Text>
        </Card>
      ) : (
        <UnlockedPreviews />
      )}
    </AccountSection>
  );
}

/** Enter a preview's code to unlock it; once it's unlocked the modal closes, and it appears on the page */
function CodeModal({ opened, onClose }: { opened: boolean; onClose: () => void }) {
  const [code, setCode] = useState("");
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [done, setDone] = useState<string | null>(null);

  const close = () => {
    onClose();
    setCode("");
    setError(null);
    setDone(null);
  };

  return (
    <Modal
      opened={opened}
      onClose={close}
      title="Enter a preview code"
      centered
      size="sm"
      styles={{ title: { fontFamily: "var(--font-heading), Georgia, serif", fontWeight: 600, fontSize: "1.15rem" } }}
    >
      {done ? (
        <Stack gap="md">
          <Alert color="green" variant="light">
            {done}
          </Alert>
          <Button color="brown" onClick={close} style={{ alignSelf: "flex-end" }}>
            Done
          </Button>
        </Stack>
      ) : (
        <form
          onSubmit={async (e) => {
            e.preventDefault();
            setBusy(true);
            const unlocked = await unlockWithCode(code);
            setBusy(false);
            if (!unlocked) {
              setError("That code doesn’t unlock anything. Check it and try again.");
              return;
            }
            const name = allSupplements.find((s) => s.preview === unlocked.id)?.name ?? "That preview";
            setDone(unlocked.already ? `${name} is already unlocked.` : `${name} is unlocked, and saved to your account.`);
          }}
        >
          <Stack gap="md">
            <Text size="sm" c="dimmed">
              A code unlocks a private preview of a book, here and on every device you sign in on.
            </Text>
            <TextInput
              label="Preview code"
              placeholder="Enter your code"
              autoComplete="off"
              spellCheck={false}
              data-autofocus
              leftSection={<IconKey size={16} />}
              value={code}
              onChange={(e) => {
                setCode(e.currentTarget.value);
                setError(null);
              }}
              error={error}
            />
            <Group justify="flex-end" gap="sm">
              <Button variant="default" onClick={close}>
                Cancel
              </Button>
              <Button type="submit" color="brown" loading={busy} disabled={!code.trim()}>
                Unlock
              </Button>
            </Group>
          </Stack>
        </form>
      )}
    </Modal>
  );
}
