"use client";

import { useEffect } from "react";
import { ErrorPage } from "@/components/ErrorPage";

/** A page that broke while loading or drawing: the header and footer stay, and it can be tried again */
export default function Error({ error, reset }: { error: Error & { digest?: string }; reset: () => void }) {
  useEffect(() => {
    console.error(error);
  }, [error]);

  return (
    <ErrorPage
      code="500"
      title="The line has broken"
      message="Something went wrong on this page. Try again, and if it keeps happening, head back home. Your saved armies are safe in your browser."
      onRetry={reset}
    />
  );
}
