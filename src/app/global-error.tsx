"use client";

import "@mantine/core/styles.css";
import "./globals.css";

import { useEffect } from "react";
import { MantineProvider } from "@mantine/core";
import { theme } from "@/theme";
import { bodyFont, headingFont, scriptFont } from "./fonts";
import { ErrorPage } from "@/components/ErrorPage";

/**
 * The whole site failed, its header and footer too (the root layout broke). Replaces the page outright, so it
 * brings its own <html> and Mantine.
 */
export default function GlobalError({ error, reset }: { error: Error & { digest?: string }; reset: () => void }) {
  useEffect(() => {
    console.error(error);
  }, [error]);

  return (
    <html lang="en" className={`${bodyFont.variable} ${headingFont.variable} ${scriptFont.variable}`}>
      <head>
        <title>Something went wrong | Army Builder</title>
      </head>
      <body>
        <MantineProvider theme={theme} defaultColorScheme="light" forceColorScheme="light">
          <ErrorPage
            code="500"
            title="The line has broken"
            message="Army Builder couldn't load. Try again, and if it keeps happening, come back a little later. Your saved armies are safe in your browser."
            onRetry={reset}
            fullScreen
          />
        </MantineProvider>
      </body>
    </html>
  );
}
