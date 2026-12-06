import { DisclaimerModal } from "@/components/DisclaimerModal";
import { rulesetMetadata } from "@/lib/rulesetPages";

// The supplement picker's details; supplements and armies below set their own
export const metadata = rulesetMetadata("hail-caesar");

export default function HailCaesarLayout({ children }: { children: React.ReactNode }) {
  return (
    <>
      <DisclaimerModal rulesetId="hail-caesar" />
      {children}
    </>
  );
}
