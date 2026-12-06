import { DisclaimerModal } from "@/components/DisclaimerModal";

// Historical forces were under Black Powder, and keep its disclaimer now they span the rule sets
export default function ForcesLayout({ children }: { children: React.ReactNode }) {
  return (
    <>
      <DisclaimerModal />
      {children}
    </>
  );
}
