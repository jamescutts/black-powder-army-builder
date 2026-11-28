"use client";

import { Fragment, useRef, useState } from "react";
import { Alert, Badge, Button, Divider, Group, List, Modal, Stack, Table, Text, Title } from "@mantine/core";
import { IconAlertTriangle, IconDownload, IconEye, IconPrinter } from "@tabler/icons-react";
import { useDisclosure } from "@mantine/hooks";
import type { AlliesRule, Nation, UnitEntry } from "@/data/types";
import type { RosterState, RosterUnitLine } from "@/types/army";
import { commanderOf, unitStatLine } from "@/lib/units";
import { brigadeTotal, lineTotal, rosterTotal } from "@/lib/points";
import { freeLines, resolveLine, type LineContext } from "@/lib/options";
import { periodText, rosterPeriod } from "@/lib/periods";
import { regimentTags } from "@/components/RosterPanel";
import { getNation, getSupplement } from "@/data";
import { attachedText, validateRoster } from "@/lib/validate";
import { loadPdfLibs } from "@/lib/pdfLibs";

function formatAllyRule(rule: AlliesRule): string {
  const names = (rule.nationIds ?? [])
    .map((id) => getNation(id)?.name)
    .filter((name): name is string => name !== undefined);
  const source = names.length > 0 ? names.join(" or ") : rule.note;
  const extra = names.length > 0 && rule.note ? ` (${rule.note})` : "";
  return `Up to ${rule.maxPercent}% of points from ${source}${extra}.`;
}

interface Props {
  nation: Nation;
  roster: RosterState;
}

function getStaffRating(unit: UnitEntry, variantLabel?: string): number | undefined {
  if (unit.staffRating !== undefined) return unit.staffRating;
  if (variantLabel && unit.variants) {
    const variant = unit.variants.find((v) => v.label === variantLabel);
    if (variant?.staffRating !== undefined) return variant.staffRating;
  }
  return undefined;
}

function UnitRow({
  nation,
  line,
  ctx,
  attached,
}: {
  nation: Nation;
  line: RosterUnitLine;
  ctx?: LineContext;
  /** "attached to 2nd Infantry Brigade", for an army battery */
  attached?: string | null;
}) {
  const resolved = resolveLine(nation, line, ctx);
  if (!resolved) return null;
  const { unit } = resolved;
  const sr = unit.category === "Command" ? getStaffRating(unit, line.variantLabel) : undefined;
  // Stats and rules as upgraded, e.g. a veteran Dragoon's Hand-to-Hand 9 and Reliable
  const stats = unitStatLine({
    ...unit,
    handToHand: resolved.handToHand,
    shooting: resolved.shooting,
    morale: resolved.morale,
    stamina: resolved.stamina,
  });
  const cost = lineTotal(nation, line, ctx);
  const isFree = !!ctx?.free?.has(line.key);

  return (
    <Table.Tr>
      <Table.Td>
        <Group gap={6} wrap="nowrap" align="center">
          <span>
            {line.qty > 1 ? `${line.qty}× ` : ""}
            {line.name?.trim() ? (
              <>
                {line.name.trim()}{" "}
                <Text span size="xs" c="dimmed">
                  · {resolved.name}
                </Text>
              </>
            ) : (
              resolved.name
            )}
            {attached && (
              <Text span size="xs" c="dimmed" fs="italic">
                {" "}
                ({attached})
              </Text>
            )}
          </span>
          {sr !== undefined && (
            <Badge size="sm" variant="light" color="brown">Staff Rating {sr}</Badge>
          )}
        </Group>
      </Table.Td>
      <Table.Td>{unit.type}</Table.Td>
      <Table.Td>{stats || "\u2014"}</Table.Td>
      <Table.Td>{resolved.special.join(", ") || "\u2014"}</Table.Td>
      <Table.Td style={{ textAlign: "right" }}>{isFree && cost === 0 ? "free" : cost}</Table.Td>
    </Table.Tr>
  );
}

function RosterContent({ nation, roster }: Props) {
  const free = freeLines(nation, roster);
  const brigadeTotals = roster.brigadeInstances.map((instance) => ({
    instance,
    bt: nation.brigades.find((b) => b.id === instance.brigadeTypeId),
    total: brigadeTotal(nation, instance, free),
  }));

  const grandTotal = rosterTotal(nation, roster);
  const period = rosterPeriod(nation, roster);
  const supplement = getSupplement(nation.supplementId);

  return (
    <Stack gap="md">
      <Group justify="space-between" align="flex-start" wrap="nowrap">
        <Group gap="sm" align="center" wrap="nowrap" style={{ minWidth: 0 }}>
          {(nation.flagFile ?? nation.flagFiles?.[0]) && (
            <div style={{
              position: "relative",
              width: 54,
              height: 36,
              borderRadius: 3,
              border: "1px solid var(--mantine-color-gray-3)",
              overflow: "hidden",
              flexShrink: 0,
            }}>
              <img
                src={nation.flagFile ?? nation.flagFiles?.[0]}
                alt={`${nation.name} flag`}
                style={{ width: "100%", height: "100%", objectFit: "cover", display: "block" }}
              />
              <div style={{
                position: "absolute",
                inset: 0,
                background: [
                  "radial-gradient(ellipse at center, transparent 40%, rgba(60,30,5,0.35) 100%)",
                  "linear-gradient(135deg, rgba(180,130,60,0.18) 0%, rgba(120,70,20,0.22) 100%)",
                ].join(", "),
                mixBlendMode: "multiply",
                pointerEvents: "none",
              }} data-flag-overlay />
            </div>
          )}
          <Stack gap={0} style={{ minWidth: 0 }}>
            <Title order={3}>{roster.armyName.trim() || nation.name}</Title>
            <Text size="sm" c="dimmed">
              {roster.armyName.trim() ? `${nation.name} \u2014 ` : ""}
              {supplement?.name ? `${supplement.name} \u2014 ` : ""}
              {period ? `${periodText(period)} \u2014 ` : ""}
              {roster.brigadeInstances.length} brigade
              {roster.brigadeInstances.length === 1 ? "" : "s"}
            </Text>
          </Stack>
        </Group>
        <Badge size="xl" variant="filled" color="brown" style={{ flexShrink: 0 }}>
          {grandTotal} pts
        </Badge>
      </Group>

      {(() => {
        // What breaks the rules in red; what the list still needs in a calmer box of its own
        const issues = validateRoster(nation, roster);
        const errors = issues.filter((i) => i.level === "error");
        const todos = issues.filter((i) => i.level === "todo");
        const historical = issues.filter((i) => i.level === "historical");
        return (
          <>
            {errors.length > 0 && (
              <Alert color="red" variant="filled" icon={<IconAlertTriangle />} title="Roster issues">
                <List size="sm" spacing={4}>
                  {errors.map((issue, idx) => (
                    <List.Item key={idx}>{issue.message}</List.Item>
                  ))}
                </List>
              </Alert>
            )}
            {todos.length > 0 && (
              <Alert color="brown" variant="light" title="Still to add">
                <List size="sm" spacing={4}>
                  {todos.map((issue, idx) => (
                    <List.Item key={idx}>{issue.message}</List.Item>
                  ))}
                </List>
              </Alert>
            )}
            {historical.length > 0 && (
              <Alert color="gray" variant="light" title="Historical departures (as the force fought)">
                <List size="sm" spacing={4}>
                  {historical.map((issue, idx) => (
                    <List.Item key={idx}>{issue.message}</List.Item>
                  ))}
                </List>
              </Alert>
            )}
          </>
        );
      })()}

      {roster.commandItems.length > 0 && (
        <>
          <Title order={4} c="brown.7" mt="sm" style={{ fontFamily: "var(--font-heading), serif" }}>
            Army Command
          </Title>
          <Stack gap="xs">
            {roster.commandItems.map((line) => {
              const unit = nation.units.find((u) => u.id === line.unitId);
              if (!unit) return null;
              const sr = getStaffRating(unit, line.variantLabel);
              const cost = lineTotal(nation, line);
              return (
                <Group gap="sm" align="center" wrap="nowrap" key={line.key}
                  style={{ padding: "8px 12px", border: "1px solid var(--mantine-color-gray-3)", borderRadius: 6 }}
                >
                  {sr !== undefined && (
                    <Group gap={8} align="center" wrap="nowrap" data-staff-rating style={{
                      flexShrink: 0,
                      padding: "6px 10px",
                      borderRadius: 6,
                      backgroundColor: "var(--mantine-color-brown-light)",
                    }}>
                      <Stack gap={0}>
                        <Text size="10px" c="dark" fw={600} tt="uppercase" lh={1}>Staff</Text>
                        <Text size="10px" c="dark" fw={600} tt="uppercase" lh={1}>Rating</Text>
                      </Stack>
                      <Text size="xl" fw={700} c="dark" lh={1}>{sr}</Text>
                    </Group>
                  )}
                  <Stack gap={2} style={{ flex: 1, minWidth: 0 }}>
                    <Text fw={600} size="sm">{commanderOf(unit, line.variantLabel).name}</Text>
                    {commanderOf(unit, line.variantLabel).special.length > 0 && (
                      <Text size="xs" c="dimmed">{commanderOf(unit, line.variantLabel).special.join(", ")}</Text>
                    )}
                  </Stack>
                  <Text fw={700} size="sm" style={{ whiteSpace: "nowrap", flexShrink: 0 }}>{cost} pts</Text>
                </Group>
              );
            })}
          </Stack>
        </>
      )}

      {brigadeTotals.map(({ instance, bt, total }) => {
        if (!bt) return null;
        const unitLines = instance.slotLines.flat();
        const commanderLine = instance.commanderLine;
        const commanderUnit = commanderLine
          ? nation.units.find((u) => u.id === commanderLine.unitId)
          : undefined;
        const commanderSr = commanderUnit && commanderLine
          ? getStaffRating(commanderUnit, commanderLine.variantLabel)
          : undefined;
        const commanderCost = commanderLine ? lineTotal(nation, commanderLine) : 0;

        return (
          <div key={instance.key}>
            <Group justify="space-between" align="baseline" mt="sm">
              <Title order={4} c="brown.7" style={{ fontFamily: "var(--font-heading), serif" }}>
                {instance.name?.trim() || bt.name}
                {/* A named brigade still says what type it is */}
                {instance.name?.trim() && (
                  <Text span size="sm" c="dimmed" fw={400} ff="body">
                    {" "}
                    · {bt.name}
                  </Text>
                )}
              </Title>
              <Text size="sm" c="dimmed">{total} pts</Text>
            </Group>

            {commanderUnit && commanderLine && (
              <Group gap="sm" align="center" wrap="nowrap" style={{ padding: "6px 0" }}>
                {commanderSr !== undefined && (
                  <Group gap={6} align="center" wrap="nowrap" data-staff-rating style={{
                    flexShrink: 0,
                    padding: "4px 8px",
                    borderRadius: 6,
                    backgroundColor: "var(--mantine-color-brown-light)",
                  }}>
                    <Stack gap={0}>
                      <Text size="9px" c="dark" fw={600} tt="uppercase" lh={1}>Staff</Text>
                      <Text size="9px" c="dark" fw={600} tt="uppercase" lh={1}>Rating</Text>
                    </Stack>
                    <Text size="lg" fw={700} c="dark" lh={1}>{commanderSr}</Text>
                  </Group>
                )}
                <Stack gap={2} style={{ flex: 1, minWidth: 0 }}>
                  <Text fw={600} size="sm">
                    {/* The player's name for him, else a famous general's own (Custer), with his post after it */}
                    {commanderLine.name?.trim() || commanderOf(commanderUnit, commanderLine.variantLabel).name}
                    {(commanderLine.name?.trim() || commanderOf(commanderUnit, commanderLine.variantLabel).named) && (
                      <Text span size="xs" c="dimmed" fw={400}>
                        {" "}
                        · {commanderUnit.name}
                      </Text>
                    )}
                  </Text>
                  {commanderOf(commanderUnit, commanderLine.variantLabel).special.length > 0 && (
                    <Text size="xs" c="dimmed">{commanderOf(commanderUnit, commanderLine.variantLabel).special.join(", ")}</Text>
                  )}
                </Stack>
                <Text fw={600} size="sm" c="dimmed" style={{ whiteSpace: "nowrap", flexShrink: 0 }}>
                  {commanderCost} pts
                </Text>
              </Group>
            )}

            {(unitLines.length > 0 || (instance.regimentSlots ?? []).some((r) => r && r.some((reg) => reg.slotLines.flat().length > 0))) && (
            <Table verticalSpacing={4} fz="xs" layout="fixed">
              <colgroup>
                <col style={{ width: "22%" }} />
                <col style={{ width: "14%" }} />
                <col style={{ width: "16%" }} />
                <col style={{ width: "40%" }} />
                <col style={{ width: "8%" }} />
              </colgroup>
              <Table.Thead>
                <Table.Tr>
                  <Table.Th>Unit</Table.Th>
                  <Table.Th>Type</Table.Th>
                  <Table.Th>Stats</Table.Th>
                  <Table.Th>Special</Table.Th>
                  <Table.Th style={{ textAlign: "right" }}>Pts</Table.Th>
                </Table.Tr>
              </Table.Thead>
              <Table.Tbody>
                {/* Regiment units */}
                {bt.slots.map((slot, slotIdx) => {
                  if (!slot.regiment) return null;
                  const regiments = instance.regimentSlots?.[slotIdx] ?? [];
                  return regiments.map((reg, regIdx) => {
                    const regLines = reg.slotLines.flat();
                    if (regLines.length === 0) return null;
                    return (
                      <Fragment key={reg.key}>
                        <Table.Tr>
                          <Table.Td colSpan={5} style={{ paddingTop: 8 }}>
                            <Text size="xs" fw={600} c="dimmed">
                              {reg.name?.trim()
                                ? `${reg.name.trim()} \u00b7 ${slot.regiment!.label} #${regIdx + 1}`
                                : `${slot.regiment!.label} #${regIdx + 1}`}
                              {regimentTags(bt, reg.options)}
                            </Text>
                          </Table.Td>
                        </Table.Tr>
                        {regLines.map((line) => (
                          <UnitRow key={line.key} nation={nation} line={line} ctx={{ bt, regimentOptions: reg.options, free }} />
                        ))}
                      </Fragment>
                    );
                  });
                })}
                {/* Flat slot units */}
                {unitLines.map((line) => (
                  <UnitRow
                    key={line.key}
                    nation={nation}
                    line={line}
                    ctx={{ bt, free }}
                    attached={attachedText(nation, roster, line.attachedTo)}
                  />
                ))}
              </Table.Tbody>
            </Table>
            )}
          </div>
        );
      })}

      <Divider />
      <Group justify="flex-end">
        <Text fw={700} size="lg">
          Total: {grandTotal} pts
        </Text>
      </Group>

      {nation.specialRules && nation.specialRules.length > 0 && (
        <>
          <Title order={4} c="brown.7" mt="sm" style={{ fontFamily: "var(--font-heading), serif" }}>
            Special Rules
          </Title>
          <List size="xs" spacing={4}>
            {nation.specialRules.map((rule, i) => (
              <List.Item key={i}>{rule}</List.Item>
            ))}
          </List>
        </>
      )}

      {nation.alliesRules && nation.alliesRules.length > 0 && (
        <>
          <Title order={4} c="brown.7" mt="sm" style={{ fontFamily: "var(--font-heading), serif" }}>
            Allied Contingents
          </Title>
          <List size="xs" spacing={4}>
            {nation.alliesRules.map((rule, i) => (
              <List.Item key={i}>{formatAllyRule(rule)}</List.Item>
            ))}
          </List>
        </>
      )}

      {nation.notes.length > 0 && (
        <>
          <Title order={4} c="brown.7" mt="sm" style={{ fontFamily: "var(--font-heading), serif" }}>
            Army Notes
          </Title>
          <List size="xs" spacing={4}>
            {nation.notes.map((note, i) => (
              <List.Item key={i}>{note}</List.Item>
            ))}
          </List>
        </>
      )}
    </Stack>
  );
}

export function RosterViewModal({ nation, roster }: Props) {
  const [opened, { open, close }] = useDisclosure(false);
  const contentRef = useRef<HTMLDivElement>(null);

  function handlePrint() {
    if (!opened) {
      open();
      setTimeout(() => window.print(), 300);
    } else {
      window.print();
    }
  }

  const [pdfLoading, setPdfLoading] = useState(false);

  async function handleDownloadPdf() {
    setPdfLoading(true);

    // Ensure modal is open so contentRef is in the DOM
    if (!opened) {
      open();
      // Wait for modal to render
      await new Promise((r) => setTimeout(r, 400));
    }

    const el = contentRef.current;
    if (!el) {
      setPdfLoading(false);
      return;
    }

    try {
      const { html2canvas, jsPDF } = await loadPdfLibs();

      // Convert SVG img elements to inline data URIs so html2canvas can render them
      const images = el.querySelectorAll("img");
      const originals: { img: HTMLImageElement; src: string }[] = [];
      await Promise.all(
        Array.from(images).map(async (img) => {
          if (!img.src.endsWith(".svg")) return;
          try {
            const resp = await fetch(img.src);
            const svgText = await resp.text();
            const dataUri = `data:image/svg+xml;base64,${btoa(unescape(encodeURIComponent(svgText)))}`;
            originals.push({ img, src: img.src });
            img.src = dataUri;
          } catch {
            // If fetch fails, leave original src
          }
        })
      );

      // Hide gradient overlays that html2canvas can't render (mixBlendMode)
      const overlays = el.querySelectorAll<HTMLElement>("[data-flag-overlay]");
      overlays.forEach((o) => { o.style.display = "none"; });

      // Wait a tick for image src changes to take effect
      await new Promise((r) => setTimeout(r, 100));

      const canvas = await html2canvas(el, {
        scale: 2,
        backgroundColor: "#ffffff",
        useCORS: true,
        logging: false,
        windowWidth: 900,
      });

      // Restore original image sources and overlays
      for (const { img, src } of originals) {
        img.src = src;
      }
      overlays.forEach((o) => { o.style.display = ""; });

      const pdf = new jsPDF({
        orientation: "portrait",
        unit: "mm",
        format: "a4",
      });
      const pageWidth = pdf.internal.pageSize.getWidth();
      const pageHeight = pdf.internal.pageSize.getHeight();
      const margin = 10;
      const usableWidth = pageWidth - margin * 2;
      const usableHeight = pageHeight - margin * 2;
      const imgWidth = usableWidth;
      const imgHeight = (canvas.height * imgWidth) / canvas.width;

      // Calculate how many pages we need
      const totalPages = Math.ceil(imgHeight / usableHeight);

      for (let page = 0; page < totalPages; page++) {
        if (page > 0) pdf.addPage();

        // Crop a section of the canvas for this page
        const sourceY = Math.round((page * usableHeight / imgHeight) * canvas.height);
        const sourceHeight = Math.round((usableHeight / imgHeight) * canvas.height);
        const pageCanvas = document.createElement("canvas");
        pageCanvas.width = canvas.width;
        pageCanvas.height = Math.min(sourceHeight, canvas.height - sourceY);
        const ctx = pageCanvas.getContext("2d");
        if (ctx) {
          ctx.drawImage(
            canvas,
            0, sourceY, canvas.width, pageCanvas.height,
            0, 0, canvas.width, pageCanvas.height
          );
        }
        const pageImgData = pageCanvas.toDataURL("image/png");
        const pageImgHeight = (pageCanvas.height * imgWidth) / canvas.width;
        pdf.addImage(pageImgData, "PNG", margin, margin, imgWidth, pageImgHeight);
      }

      pdf.save(`${(roster.armyName.trim() || nation.name).replace(/[^a-zA-Z0-9]/g, "-")}-roster.pdf`);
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
      </Stack>

      <Modal
        opened={opened}
        onClose={close}
        title="Army Roster"
        size="90%"
        centered
      >
        <div ref={contentRef}>
          <RosterContent nation={nation} roster={roster} />
        </div>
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
