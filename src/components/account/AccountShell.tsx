"use client";

import Link from "next/link";
import { useEffect, useRef, useState } from "react";
import { usePathname, useRouter } from "next/navigation";
import { Container, Group, Stack, Text, Title } from "@mantine/core";
import {
  IconArrowUpRight,
  IconLayoutDashboard,
  IconLockOpen,
  IconSettings,
  IconSwords,
} from "@tabler/icons-react";
import { useSession } from "@/lib/authClient";
import { useSyncStatus } from "@/lib/cloudSync";
import { listSaved, LISTS_CHANGED_EVENT } from "@/lib/storage";

const OVERVIEW = {
  href: "/account",
  label: "Overview",
  icon: IconLayoutDashboard,
};
const SECTIONS = [
  { href: "/account/unlocked", label: "Unlocked content", icon: IconLockOpen },
  { href: "/account/settings", label: "Settings", icon: IconSettings },
];

/**
 * My account's pages: the title, laid out as My armies, then a side menu beside the section open: its sections
 * (Overview, Unlocked content, Settings), and a link to My armies, whose armies are saved to the account. On a
 * phone the menu runs across the top instead. Arriving signed out goes to the sign-in page (components/SignIn.tsx);
 * signing out here (or deleting the account) goes to the home page.
 */
export function AccountShell({ children }: { children: React.ReactNode }) {
  const router = useRouter();
  const pathname = usePathname().replace(/\/$/, "");
  const { data: session, isPending } = useSession();
  // Whether someone was signed in on this page: once they sign out, they're done here, so it's home, not sign-in
  const wasSignedIn = useRef(false);
  useEffect(() => {
    if (session) wasSignedIn.current = true;
    else if (!isPending) router.replace(wasSignedIn.current ? "/" : "/sign-in");
  }, [isPending, session, router]);

  return (
    <Container size="xl" py="lg">
      <Stack gap="lg">
        <Stack gap={4}>
          <Title order={1} className="army-title">
            My account
          </Title>
          <Text size="sm" c="dimmed">
            {session ? (
              <>
                Signed in as <strong>{session.user.email}</strong>.
              </>
            ) : (
              "Checking whether you’re signed in…"
            )}
          </Text>
        </Stack>

        <div className="account-layout">
          <nav aria-label="My account" className="account-nav">
            {[OVERVIEW].map(navLink)}
            <ArmiesLink />
            {SECTIONS.map(navLink)}
          </nav>
          <div className="account-content">{session ? children : null}</div>
        </div>
      </Stack>
    </Container>
  );

  function navLink({ href, label, icon: Icon }: (typeof SECTIONS)[number]) {
    return (
      <Link
        key={href}
        href={href}
        className="account-nav-link"
        data-active={pathname === href || undefined}
        aria-current={pathname === href ? "page" : undefined}
      >
        <Icon size={18} aria-hidden />
        {label}
      </Link>
    );
  }
}

/** My armies, from the account's menu: how many, and a cloud for whether they're all saved to the account */
function ArmiesLink() {
  const status = useSyncStatus();
  const [count, setCount] = useState<number | null>(null);
  useEffect(() => {
    const refresh = () => setCount(listSaved().length);
    refresh();
    window.addEventListener(LISTS_CHANGED_EVENT, refresh);
    return () => window.removeEventListener(LISTS_CHANGED_EVENT, refresh);
  }, []);
  const label =
    status === "syncing"
      ? "Saving to your account…"
      : status === "offline" || status === "error"
        ? "Not all saved to your account yet"
        : "Saved to your account";
  return (
    <Link href="/armies" className="account-nav-link" title={label} aria-label={`My armies: ${label.toLowerCase()}`}>
      <IconSwords size={18} aria-hidden />
      My armies
      {count !== null && count > 0 && (
        <span className="account-nav-count">{count}</span>
      )}
      <IconArrowUpRight size={14} aria-hidden className="account-nav-out" />
    </Link>
  );
}

/** A section's heading and what it's for, at the top of each account page */
export function AccountSection({
  title,
  intro,
  action,
  children,
}: {
  title: string;
  intro?: React.ReactNode;
  /** A button across from the title */
  action?: React.ReactNode;
  children: React.ReactNode;
}) {
  return (
    <Stack gap="md">
      <Group justify="space-between" align="flex-start" gap="md" wrap="nowrap">
        <Stack gap={2}>
          <Title order={2} fz="h3" c="brown.8">
            {title}
          </Title>
          {intro && (
            <Text size="sm" c="dimmed">
              {intro}
            </Text>
          )}
        </Stack>
        {action}
      </Group>
      {children}
    </Stack>
  );
}
