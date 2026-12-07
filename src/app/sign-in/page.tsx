import type { Metadata } from "next";
import { SignIn } from "@/components/SignIn";
import { pageMeta, SITE_IMAGE } from "@/lib/meta";

// Signing in: a page of its own, without the site's header and footer (components/SiteChrome.tsx)
export const metadata: Metadata = {
  ...pageMeta({
    title: "Sign in",
    description: "Sign in to Army Builder with a link sent to your email.",
    path: "/sign-in",
    image: SITE_IMAGE,
  }),
  robots: { index: false },
};

export default function SignInPage() {
  return <SignIn />;
}
