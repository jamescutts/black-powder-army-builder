"use client";

import { useState } from "react";
import { useRouter } from "next/navigation";
import { Alert, Button, Card, Divider, Group, Stack, Text, TextInput } from "@mantine/core";
import { IconDevices, IconLogout, IconTrash } from "@tabler/icons-react";
import { authClient, signOut, useSession } from "@/lib/authClient";
import { stop as stopSync } from "@/lib/cloudSync";
import { ConfirmModal } from "@/components/ConfirmModal";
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
      <ConfirmModal
        opened={confirmDelete}
        title="Delete your account?"
        confirmLabel="Delete account"
        cancelLabel="Cancel"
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
        onCancel={() => setConfirmDelete(false)}
      >
        This deletes your account and the armies and previews saved to it, on every device. Armies already in this
        browser stay here. It can&apos;t be undone.
      </ConfirmModal>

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
