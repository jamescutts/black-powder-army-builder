"use client";

import Link from "next/link";
import { Button, Container, Stack, Text, Title } from "@mantine/core";
import { usePreviewOpen } from "@/lib/preview";

/**
 * A page in private preview (lib/preview.ts): its content once this browser has unlocked the preview, nothing while
 * that isn't known yet, and otherwise a note that the page isn't available, as for one that doesn't exist.
 */
export function PreviewGate({ preview, children }: { preview: string | undefined; children: React.ReactNode }) {
  const open = usePreviewOpen(preview);
  if (open === undefined) return null;
  if (open) return <>{children}</>;
  return (
    <Container size="sm" py={96}>
      <Stack gap="md" align="flex-start">
        <Title order={1} className="army-title">
          Page not found
        </Title>
        <Text c="brown.9">This page isn&apos;t available.</Text>
        <Button component={Link} href="/black-powder" color="brown.7">
          Back to Black Powder
        </Button>
      </Stack>
    </Container>
  );
}
