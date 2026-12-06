import { DisclaimerModal } from "@/components/DisclaimerModal";
import { rulesetMetadata } from "@/lib/rulesetPages";

// The supplement picker's details; supplements and armies below set their own
export const metadata = rulesetMetadata("pike-and-shotte");

export default function PikeAndShotteLayout({ children }: { children: React.ReactNode }) {
  return (
    <>
      <DisclaimerModal rulesetId="pike-and-shotte" />
      {children}
    </>
  );
}
