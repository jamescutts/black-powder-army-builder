import type { Metadata } from "next";
import { nationMetadata, nationParams } from "@/lib/rulesetPages";

// Every army list is built ahead of time, so the installed app can save them all for use offline (app/sw.js)
export function generateStaticParams() {
  return nationParams("pike-and-shotte");
}

// The builder page runs in the browser, so its title and description are set here instead
export async function generateMetadata({
  params,
}: {
  params: Promise<{ supplement: string; nation: string }>;
}): Promise<Metadata> {
  const { supplement, nation } = await params;
  return nationMetadata("pike-and-shotte", supplement, nation);
}

export default function NationLayout({ children }: { children: React.ReactNode }) {
  return children;
}
