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
    <Container size="sm" py={64} className="not-found">
      <Stack gap="md" align="center" ta="center">
        <Text className="not-found-code" aria-hidden>
          404
        </Text>
        <Title order={1} className="army-title">
          Lost in the fog of war
        </Title>
        <Text size="md" c="brown.9" maw={520} style={{ lineHeight: 1.55 }}>
          There&apos;s no page at this address. It may have moved, or the link may be mistyped. Your saved armies are
          safe in My armies.
        </Text>
        <NotFoundLinks />
      </Stack>
    </Container>
  );
}
