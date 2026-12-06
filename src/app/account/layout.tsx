import { AccountShell } from "@/components/account/AccountShell";

// My account's pages share its title and the side menu between them (components/account/AccountShell.tsx)
export default function AccountLayout({ children }: { children: React.ReactNode }) {
  return <AccountShell>{children}</AccountShell>;
}
