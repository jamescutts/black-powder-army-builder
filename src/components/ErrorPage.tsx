"use client";

import Link from "next/link";
import { Button, Container, Group, Stack, Text, Title } from "@mantine/core";

/**
 * The site's error pages (not found, something broke): a big code over a short message, centred between the
 * header and footer, with a way back. `onRetry` adds a Try again button, for errors a second try may clear.
 */
export function ErrorPage({
  code,
  title,
  message,
  onRetry,
  fullScreen = false,
}: {
  code: string;
  title: string;
  message: React.ReactNode;
  onRetry?: () => void;
  /** With no header or footer around it (the whole site failed), centred in the window instead */
  fullScreen?: boolean;
}) {
  return (
    <Container size="sm" py={64} className="error-page" data-full-screen={fullScreen || undefined}>
      <Stack gap="md" align="center" ta="center">
        <Text className="error-page-code" aria-hidden>
          {code}
        </Text>
        <Title order={1} className="army-title">
          {title}
        </Title>
        <Text size="md" c="brown.9" maw={520} style={{ lineHeight: 1.55 }}>
          {message}
        </Text>
        <Group gap="sm" mt="sm" justify="center">
          {onRetry && <Button onClick={onRetry}>Try again</Button>}
          <Button component={Link} href="/" variant={onRetry ? "default" : "filled"}>
            Home
          </Button>
          <Button component={Link} href="/armies" variant="default">
            My armies
          </Button>
          {!onRetry && (
            <Button component={Link} href="/forces" variant="default">
              Historical forces
            </Button>
          )}
        </Group>
      </Stack>
    </Container>
  );
}
