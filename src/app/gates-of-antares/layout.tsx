import { DisclaimerModal } from "@/components/DisclaimerModal";
import { rulesetMetadata } from "@/lib/rulesetPages";

// The supplement picker's details; supplements and armies below set their own
export const metadata = rulesetMetadata("gates-of-antares");

export default function GatesOfAntaresLayout({ children }: { children: React.ReactNode }) {
  return (
    <>
      <DisclaimerModal rulesetId="gates-of-antares" />
      {children}
    </>
  );
}
