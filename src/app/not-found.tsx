import type { Metadata } from "next";
import { Container, Stack, Text, Title } from "@mantine/core";
import { NotFoundLinks } from "@/components/NotFoundLinks";

export const metadata: Metadata = {
  title: "Page not found",
  robots: { index: false },
};

/** Any address the site doesn't have, or a list, book or battle that isn't there */
export default function NotFound() {
  return (
    <Container size="sm" py={64}>
      <Stack gap="md" align="flex-start">
        <Text size="sm" c="dimmed" fw={600} tt="uppercase" style={{ letterSpacing: "0.08em" }}>
          404
        </Text>
        <Title order={1} className="army-title">
          Lost in the fog of war
        </Title>
        <Text size="md" c="brown.9" style={{ lineHeight: 1.55 }}>
          There&apos;s no page at this address. It may have moved, or the link may be mistyped. Your saved armies are
          safe in My armies.
        </Text>
        <NotFoundLinks />
      </Stack>
    </Container>
  );
}
