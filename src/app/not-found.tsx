import type { Metadata } from "next";
import { ErrorPage } from "@/components/ErrorPage";

export const metadata: Metadata = {
  title: "Page not found",
  robots: { index: false },
};

/** Any address the site doesn't have, or a list, book or battle that isn't there */
export default function NotFound() {
  return (
    <ErrorPage
      code="404"
      title="Lost in the fog of war"
      message="There's no page at this address. It may have moved, or the link may be mistyped. Your saved armies are safe in My armies."
    />
  );
}
