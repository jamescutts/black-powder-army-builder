"use client";

import { useState } from "react";
import { Button, Group, Modal, Stack } from "@mantine/core";
import { IconBook, IconDownload, IconExternalLink, IconEye, IconPrinter } from "@tabler/icons-react";
import { useDisclosure, useMediaQuery } from "@mantine/hooks";
import type { Nation } from "@/data/types";
import type { RosterState } from "@/types/army";
import { rosterSheet } from "@/lib/rosterSheet";
import { RosterSheetView } from "@/components/RosterSheetView";
import { loadPdfLibs } from "@/lib/pdfLibs";
import { getSupplement } from "@/data";
import { getRuleset } from "@/data/rulesets";

interface Props {
  nation: Nation;
  roster: RosterState;
}

export function RosterViewModal({ nation, roster }: Props) {
  const [opened, { open, close }] = useDisclosure(false);
  // Full screen on a phone, where a modal's margins only squeeze the sheet
  const phone = useMediaQuery("(max-width: 36em)");

  function handlePrint() {
    if (!opened) {
      open();
      setTimeout(() => window.print(), 300);
    } else {
      window.print();
    }
  }

  const [pdfLoading, setPdfLoading] = useState(false);

  // Where to buy the list's book and the rulebook it's played with: the lists are no use without them
  const supplement = getSupplement(nation.supplementId);
  const bookLink = supplement?.link;
  const rulesLink = getRuleset(supplement?.ruleset).link;

  // Real text, built from the same sheet as the view; it needn't be open
  async function handleDownloadPdf() {
    setPdfLoading(true);
    try {
      const { rosterPdfBlob } = await loadPdfLibs();
      const blob = await rosterPdfBlob(rosterSheet(nation, roster));
      const url = URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = url;
      a.download = `${(roster.armyName.trim() || nation.name).replace(/[^a-zA-Z0-9]+/g, "-")}-roster.pdf`;
      document.body.appendChild(a);
      a.click();
      a.remove();
      setTimeout(() => URL.revokeObjectURL(url), 10_000);
    } catch (err) {
      console.error("PDF generation failed:", err);
    } finally {
      setPdfLoading(false);
    }
  }

  return (
    <>
      <Stack gap="xs">
        <Button
          color="brown"
          leftSection={<IconEye size={16} />}
          onClick={open}
          fullWidth
        >
          View Roster
        </Button>
        <Group grow>
          <Button
            color="brown"
            variant="light"
            className="roster-secondary-button"
            leftSection={<IconPrinter size={16} />}
            onClick={handlePrint}
          >
            Print
          </Button>
          <Button
            color="brown"
            variant="light"
            className="roster-secondary-button"
            leftSection={<IconDownload size={16} />}
            onClick={handleDownloadPdf}
            loading={pdfLoading}
          >
            Download PDF
          </Button>
        </Group>
        <Group grow gap="xs">
          {bookLink && (
            <Button
              component="a"
              href={bookLink.url}
              target="_blank"
              rel="noopener"
              title={bookLink.label}
              color="brown"
              variant="subtle"
              size="compact-sm"
              leftSection={<IconBook size={15} />}
              rightSection={<IconExternalLink size={13} />}
            >
              {bookLink.url.includes("warlordgames") ? "Buy the book" : "Get the book"}
            </Button>
          )}
          <Button
            component="a"
            href={rulesLink.url}
            target="_blank"
            rel="noopener"
            title={rulesLink.label}
            color="brown"
            variant="subtle"
            size="compact-sm"
            leftSection={<IconBook size={15} />}
            rightSection={<IconExternalLink size={13} />}
          >
            Buy the rules
          </Button>
        </Group>
      </Stack>

      <Modal
        opened={opened}
        onClose={close}
        title="Army roster"
        size={960}
        fullScreen={phone}
        centered
        className="sheet-modal"
      >
        <RosterSheetView sheet={rosterSheet(nation, roster)} />
        <Group grow mt="lg">
          <Button
            color="brown"
            leftSection={<IconPrinter size={16} />}
            onClick={handlePrint}
          >
            Print
          </Button>
          <Button
            color="brown"
            leftSection={<IconDownload size={16} />}
            onClick={handleDownloadPdf}
            loading={pdfLoading}
          >
            Download PDF
          </Button>
        </Group>
      </Modal>
    </>
  );
}
