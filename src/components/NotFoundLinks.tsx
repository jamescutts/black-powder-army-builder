"use client";

import Link from "next/link";
import { Button, Group } from "@mantine/core";

/** The 404 page's way back: home, the user's own armies, and the historical forces */
export function NotFoundLinks() {
  return (
    <Group gap="sm" mt="sm" justify="center">
      <Button component={Link} href="/">
        Home
      </Button>
      <Button component={Link} href="/armies" variant="default">
        My armies
      </Button>
      <Button component={Link} href="/forces" variant="default">
        Historical forces
      </Button>
    </Group>
  );
}
