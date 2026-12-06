import { DisclaimerModal } from "@/components/DisclaimerModal";
import { rulesetMetadata } from "@/lib/rulesetPages";

// The supplement picker's details; supplements and armies below set their own
export const metadata = rulesetMetadata("black-powder");

export default function BlackPowderLayout({ children }: { children: React.ReactNode }) {
  return (
    <>
      <DisclaimerModal />
      {children}
    </>
  );
}
