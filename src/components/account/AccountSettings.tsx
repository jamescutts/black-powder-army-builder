"use client";

import { useState } from "react";
import { useRouter } from "next/navigation";
import { Alert, Button, Card, Divider, Group, Modal, Stack, Text, TextInput } from "@mantine/core";
import { IconDevices, IconLogout, IconTrash } from "@tabler/icons-react";
import { authClient, signOut, useSession } from "@/lib/authClient";
import { stop as stopSync } from "@/lib/cloudSync";
import { AccountSection } from "./AccountShell";

/** The account's email, signing out (here or everywhere), and deleting the account */
export function AccountSettings() {
  const router = useRouter();
  const { data: session, refetch } = useSession();
  const [busy, setBusy] = useState<"out" | "everywhere" | "delete" | null>(null);
  const [confirmDelete, setConfirmDelete] = useState(false);
  const [error, setError] = useState<string | null>(null);
  if (!session) return null;

  return (
    <AccountSection title="Settings">
      <DeleteModal
        opened={confirmDelete}
        onCancel={() => setConfirmDelete(false)}
        onConfirm={async () => {
          setConfirmDelete(false);
          setBusy("delete");
          setError(null);
          const { error } = await authClient.deleteUser();
          setBusy(null);
          if (error) {
            setError(
              error.code === "SESSION_EXPIRED"
                ? "For your safety, deleting your account needs a recent sign-in. Sign out, sign in again, then delete it."
                : (error.message ?? "Couldn’t delete your account. Please try again.")
            );
            return;
          }
          stopSync();
          router.replace("/");
          await refetch();
        }}
      />

      {error && (
        <Alert color="red" variant="light">
          {error}
        </Alert>
      )}

      <Card withBorder radius="md" padding="lg">
        <Stack gap="md">
          <Text ff="heading" fw={600} fz="lg" c="brown.8">
            Your details
          </Text>
          <TextInput label="Email" value={session.user.email} readOnly description="Sign-in links are sent here." />
        </Stack>
      </Card>

      <Card withBorder radius="md" padding="lg">
        <Stack gap="md">
          <Text ff="heading" fw={600} fz="lg" c="brown.8">
            Signing out
          </Text>
          <Text size="sm" c="dimmed">
            Signing out keeps the armies already in this browser here; they just stop saving to your account until you
            sign in again.
          </Text>
          <Group gap="sm">
            <Button
              variant="default"
              leftSection={<IconLogout size={16} />}
              loading={busy === "out"}
              onClick={async () => {
                setBusy("out");
                await signOut();
                await refetch();
              }}
            >
              Sign out
            </Button>
            <Button
              variant="default"
              leftSection={<IconDevices size={16} />}
              loading={busy === "everywhere"}
              onClick={async () => {
                setBusy("everywhere");
                await authClient.revokeSessions();
                await refetch();
              }}
            >
              Sign out everywhere
            </Button>
          </Group>
        </Stack>
      </Card>

      <Card withBorder radius="md" padding="lg" className="account-danger">
        <Stack gap="md">
          <Text ff="heading" fw={600} fz="lg" c="red.8">
            Delete account
          </Text>
          <Divider />
          <Group justify="space-between" gap="md">
            <Text size="sm" c="dimmed" maw={520}>
              Deletes your account and everything saved to it. Armies in this browser stay here.
            </Text>
            <Button color="red" variant="light" leftSection={<IconTrash size={16} />} loading={busy === "delete"} onClick={() => setConfirmDelete(true)}>
              Delete account
            </Button>
          </Group>
        </Stack>
      </Card>
    </AccountSection>
  );
}

const DELETE_WORD = "DELETE";

/**
 * Asks before the account is deleted, and only once DELETE has been typed: the Delete account button stays off until
 * then, so it can't be pressed by mistake
 */
function DeleteModal({ opened, onConfirm, onCancel }: { opened: boolean; onConfirm: () => void; onCancel: () => void }) {
  const [typed, setTyped] = useState("");
  const ready = typed.trim().toUpperCase() === DELETE_WORD;
  const close = () => {
    setTyped("");
    onCancel();
  };
  return (
    <Modal
      opened={opened}
      onClose={close}
      title="Delete your account?"
      centered
      size="sm"
      styles={{ title: { fontFamily: "var(--font-heading), Georgia, serif", fontWeight: 600, fontSize: "1.15rem" } }}
    >
      <form
        onSubmit={(e) => {
          e.preventDefault();
          if (!ready) return;
          setTyped("");
          onConfirm();
        }}
      >
        <Stack gap="md">
          <Text size="sm">
            This deletes your account and the armies and previews saved to it, on every device. Armies already in this
            browser stay here. It can&apos;t be undone.
          </Text>
          <TextInput
            label={
              <>
                Type <strong>{DELETE_WORD}</strong> to confirm
              </>
            }
            aria-label={`Type ${DELETE_WORD} to confirm`}
            autoComplete="off"
            spellCheck={false}
            data-autofocus
            value={typed}
            onChange={(e) => setTyped(e.currentTarget.value)}
          />
          <Group justify="flex-end" gap="sm">
            <Button variant="default" onClick={close}>
              Cancel
            </Button>
            <Button type="submit" color="red" leftSection={<IconTrash size={16} />} disabled={!ready}>
              Delete account
            </Button>
          </Group>
        </Stack>
      </form>
    </Modal>
  );
}
