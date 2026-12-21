"use client";

import { useEffect, useState } from "react";
import {
  ActionIcon,
  Badge,
  Button,
  Chip,
  Collapse,
  Divider,
  Group,
  Notification,
  Paper,
  Select,
  Stack,
  Text,
  TextInput,
  Title,
  Tooltip,
  UnstyledButton,
} from "@mantine/core";
import { IconAlertTriangle, IconChevronDown, IconCircleDashed, IconCopy, IconPencil, IconPlus, IconTrash } from "@tabler/icons-react";
import type { HistoricalForce, Nation, RegimentDef } from "@/data/types";
import type { RosterBrigadeInstance, RosterRegimentInstance, RosterState, RosterUnitLine } from "@/types/army";
import { UnitLineEditor } from "./UnitLineEditor";
import { RegimentFlag } from "./RegimentFlag";
import { InlineName } from "./InlineName";
import { PeriodPicker } from "./PeriodPicker";
import { CommanderPortrait } from "./CommanderPortrait";
import { commanderPortrait } from "@/lib/portraits";
import { unitPeriodBlocked } from "@/lib/periods";
import { commanderOf, commanderPeriodBlocked, commanderRatingText, defaultVariantLabel, famousInUse, famousOf, unitCost } from "@/lib/units";
import { brigadeTotal, brigadeUnits, lineTotal, rosterTotal, unitsText } from "@/lib/points";
import { newBrigadeInstance } from "@/lib/newRoster";
import { regimentBlockedReason, slotLockedReason, unitBlockedInRegimentSlot, unitBlockedInSlot } from "@/lib/availability";
import {
  attachTargets,
  batteriesIn,
  freeLines,
  optionsForRegiment,
  regimentOptionBlocked,
  regimentOptionCost,
  resolveLine,
  toggleRegimentOption,
} from "@/lib/options";
import { newKey } from "@/lib/id";
import { termsFor } from "@/data";
import { capital } from "@/data/rulesets";
import { limitBadge } from "@/lib/limitBadge";
import { attachedText, brigadeDisplayName, brigadeIssueText, brigadeLabel, REVEAL_BRIGADE_EVENT, validateRoster } from "@/lib/validate";
import {
  brigadeCommandRule,
  countByType,
  effectiveMax,
  effectiveSlotMax,
  requirementLabel,
  requirementMet,
  unmetCommandRequirement,
} from "@/lib/brigadeLimits";

interface Props {
  nation: Nation;
  roster: RosterState;
  onChange: (roster: RosterState) => void;
  /** Start with every brigade folded, as a historical force opens, so its whole order of battle shows at a glance */
  startCollapsed?: boolean;
  /** What the historical force the list came from leaves out, shown after its brigades */
  missing?: HistoricalForce["missing"];
  /** An allied contingent's brigades: no command of its own, its brigades shown from the start */
  ally?: boolean;
}

export function BrigadeBoard({ nation, roster, onChange, startCollapsed = false, missing, ally = false }: Props) {
  // What the list's rule set calls brigades and ratings (Pike & Shotte's battalia and Command Rating)
  const t = termsFor(nation);
  // Army-level commanders only: exclude any Command unit that's tied to a brigade, either as
  // its required commander or as a purchasable option within one of its slots (e.g. a
  // subordinate commander attached to an Infantry Brigade).
  const brigadeScopedCommandIds = new Set<string>();
  for (const b of nation.brigades) {
    if (b.commanderUnitId) brigadeScopedCommandIds.add(b.commanderUnitId);
    for (const slot of b.slots) {
      for (const id of slot.unitIds) brigadeScopedCommandIds.add(id);
      if (slot.regiment) {
        for (const rSlot of slot.regiment.slots) {
          for (const id of rSlot.unitIds) brigadeScopedCommandIds.add(id);
        }
      }
    }
  }
  const commandUnits = nation.units.filter(
    (u) => u.category === "Command" && !brigadeScopedCommandIds.has(u.id)
  );

  // Total army points, used for points-scaled slot maximums (e.g. Earthworks "1 per 500 pts").
  // Units the army gets for free (Russia's Cossack regiment), taken off their brigade's points
  const free = freeLines(nation, roster);
  const brigadePoints = (bi: RosterBrigadeInstance) => brigadeTotal(nation, bi, free);
  const armyTotalPoints = rosterTotal(nation, roster);

  // Brigade types that can't be added right now (at their limit, or waiting on another brigade type)
  // stay in the picker, greyed out with the reason, so the list still shows everything the army can take.
  // Another campaign period's brigade types are left out of the picker altogether
  const brigadeOptions = nation.brigades.filter((bt) => !bt.periodBlocked).map((bt) => {
    const max = effectiveMax(bt, roster.brigadeInstances);
    const atMax = countByType(roster.brigadeInstances, bt.id) >= max;
    // A brigade type the army can't take alongside one it already has (Cavalry or Landwehr Cavalry)
    const excludedBy = nation.brigades.find(
      (other) =>
        (bt.excludesBrigadeTypes?.includes(other.id) || other.excludesBrigadeTypes?.includes(bt.id)) &&
        roster.brigadeInstances.some((bi) => bi.brigadeTypeId === other.id)
    );
    const blocked = !requirementMet(bt, roster.brigadeInstances);
    // Kept out, or waiting on other brigades, by the army commander's choice (Guard Cavalry only with the Sultan)
    const commandRule = brigadeCommandRule(nation, roster, bt.id) ?? unmetCommandRequirement(nation, roster, bt.id);
    const ratioCapped = bt.maxRatio && max < bt.max;
    const ratioNames = bt.maxRatio?.brigadeTypeIds
      .map((id) => nation.brigades.find((b) => b.id === id)?.name ?? id)
      .join("/");
    const reason = excludedBy
      ? `not with a ${excludedBy.name}`
      : commandRule
      ? commandRule.label.charAt(0).toLowerCase() + commandRule.label.slice(1)
      : blocked
      ? requirementLabel(bt, nation.brigades)?.replace(/^Requires/, "needs")
      : atMax
        ? ratioCapped
          ? bt.maxRatio!.onlyWithout
            ? `1 per ${ratioNames} without ${bt.maxRatio!.onlyWithout
                .map((id) => nation.units.find((u) => u.id === id)?.name ?? id)
                .join(" or ")} attached`
            : `1 per ${bt.maxRatio!.ratio} × ${ratioNames}`
          : `limit of ${max} reached`
        : null;
    return { value: bt.id, label: reason ? `${bt.name} (${reason})` : bt.name, disabled: !!reason };
  });

  // Brigades folded down to a one-line summary, so a big army stays easy to scan. Everything starts
  // open (folded for a historical force just opened), and new brigades are added open.
  const [collapsed, setCollapsed] = useState<Set<string>>(
    () => new Set(startCollapsed ? roster.brigadeInstances.map((bi) => bi.key) : [])
  );
  const toggleCollapsed = (key: string) =>
    setCollapsed((prev) => {
      const next = new Set(prev);
      if (next.has(key)) next.delete(key);
      else next.add(key);
      return next;
    });
  // Each brigade's own problems, shown on its card (the roster panel links here): what breaks the rules
  // in red, and what it still needs calmly, leaving out needs its slot badges already show
  const issuesByBrigade = new Map<
    string,
    { errors: string[]; todos: { text: string; onSlot: boolean }[]; historical: string[] }
  >();
  for (const issue of validateRoster(nation, roster)) {
    if (!issue.brigadeKey) continue;
    const bi = roster.brigadeInstances.find((b) => b.key === issue.brigadeKey);
    const name = nation.brigades.find((b) => b.id === bi?.brigadeTypeId)?.name ?? "";
    const entry = issuesByBrigade.get(issue.brigadeKey) ?? { errors: [], todos: [], historical: [] };
    const text = brigadeIssueText(issue.message, name);
    if (issue.level === "error") entry.errors.push(text);
    else if (issue.level === "historical") entry.historical.push(text);
    else entry.todos.push({ text, onSlot: !!issue.shownOnSlot });
    issuesByBrigade.set(issue.brigadeKey, entry);
  }

  // The roster's "fix this" links open the brigade if it's folded, then bring it into view
  useEffect(() => {
    function reveal(e: Event) {
      const key = (e as CustomEvent<string>).detail;
      setCollapsed((prev) => {
        if (!prev.has(key)) return prev;
        const next = new Set(prev);
        next.delete(key);
        return next;
      });
      requestAnimationFrame(() => {
        const el = document.getElementById(`brigade-${key}`);
        el?.scrollIntoView({ behavior: "smooth", block: "start" });
        el?.focus({ preventScroll: true });
      });
    }
    window.addEventListener(REVEAL_BRIGADE_EVENT, reveal);
    return () => window.removeEventListener(REVEAL_BRIGADE_EVENT, reveal);
  }, []);

  const allCollapsed =
    roster.brigadeInstances.length > 0 && roster.brigadeInstances.every((bi) => collapsed.has(bi.key));

  /**
   * What a folded brigade still shows, broken down as the roster card is: its commander, a line per
   * regiment, then a line for its other units (support, artillery), with matching units counted
   * together, e.g. "Infantry Regiment #1 · Guard status: 2× Guard Musketeer (Large), Guard Fusilier".
   */
  const brigadeSummary = (bi: RosterBrigadeInstance) => {
    const bt = nation.brigades.find((b) => b.id === bi.brigadeTypeId);
    const commanderUnit = bi.commanderLine ? nation.units.find((u) => u.id === bi.commanderLine!.unitId) : undefined;
    // A famous general picked as a Staff Rating (Custer) by his own name, with just the rating after it
    const fielded = commanderUnit ? commanderOf(commanderUnit, bi.commanderLine?.variantLabel) : undefined;
    const variant = commanderUnit?.variants?.find((v) => v.label === bi.commanderLine?.variantLabel);
    const rating = fielded?.named
      ? ` (${t.rating} ${variant?.staffRating})`
      : bi.commanderLine?.variantLabel
        ? ` (${bi.commanderLine.variantLabel})`
        : "";
    const commander = commanderUnit
      ? `${bi.commanderLine!.name?.trim() ? `${bi.commanderLine!.name.trim()} \u00b7 ` : ""}${fielded!.name}${rating}`
      : null;

    // "2× Musketeer, Fusilier (Veteran)": units with the same type and upgrades counted together
    const countUnits = (entries: { line: RosterUnitLine; regimentOptions?: string[] }[]) => {
      const counts = new Map<string, number>();
      for (const { line: l, regimentOptions } of entries) {
        const resolved = resolveLine(nation, l, { bt, regimentOptions });
        if (!resolved) continue;
        let label = l.variantLabel && resolved.unit === resolved.base ? `${resolved.name} (${l.variantLabel})` : resolved.name;
        const attached = attachedText(nation, roster, l.attachedTo);
        if (attached) label += `, ${attached}`;
        counts.set(label, (counts.get(label) ?? 0) + l.qty);
      }
      return [...counts].map(([label, qty]) => (qty > 1 ? `${qty}\u00d7 ${label}` : label)).join(", ");
    };

    const groups: { label: string; units: string; flag?: string }[] = [];
    bt?.slots.forEach((slot, si) => {
      if (!slot.regiment) return;
      (bi.regimentSlots?.[si] ?? []).forEach((reg, ri) => {
        const upgrades = (bt.options ?? []).filter((o) => reg.options?.includes(o.id)).map((o) => o.label);
        const label = [reg.name?.trim() || `${slot.regiment!.label} #${ri + 1}`, ...upgrades].join(" \u00b7 ");
        const units = countUnits(reg.slotLines.flat().map((line) => ({ line, regimentOptions: reg.options })));
        groups.push({ label, units: units || "no battalions yet" });
      });
    });
    // A unit given its own name (a cavalry regiment, a numbered battery) gets a line of its own, as a regiment
    // does; the rest are counted together on one line
    const lines = bi.slotLines.flat();
    for (const line of lines) {
      if (!line.name?.trim()) continue;
      const units = countUnits([{ line }]);
      if (units) groups.push({ label: line.name.trim(), units, flag: line.flag });
    }
    const others = countUnits(lines.filter((l) => !l.name?.trim()).map((line) => ({ line })));
    return { commander, groups, others, empty: groups.length === 0 && !others };
  };

  // After a brigade or regiment is removed, a notice offers to put it back. It re-inserts the removed
  // piece into whatever the roster is by then, so other edits made meanwhile aren't lost.
  const [undo, setUndo] = useState<{ message: string; restore: (r: RosterState) => RosterState } | null>(null);
  useEffect(() => {
    if (!undo) return;
    const t = setTimeout(() => setUndo(null), 8000);
    return () => clearTimeout(t);
  }, [undo]);

  const [pickedBrigadeTypeId, setPickedBrigadeTypeId] = useState<string | null>(
    nation.brigades[0]?.id ?? null
  );

  const pickedIsAvailable = brigadeOptions.some((o) => o.value === pickedBrigadeTypeId && !o.disabled);

  function handleAddBrigade() {
    const bt = nation.brigades.find((b) => b.id === pickedBrigadeTypeId);
    if (!bt || !pickedIsAvailable) return;
    onChange({ ...roster, brigadeInstances: [...roster.brigadeInstances, newBrigadeInstance(nation, bt)] });
  }

  // The brigade whose name is being edited in its title, if any
  const [renamingKey, setRenamingKey] = useState<string | null>(null);

  function handleRenameBrigade(key: string, name: string) {
    setRenamingKey(null);
    onChange({
      ...roster,
      brigadeInstances: roster.brigadeInstances.map((bi) =>
        bi.key === key ? { ...bi, name: name.trim() || undefined } : bi
      ),
    });
  }

  function handleRemoveBrigade(key: string) {
    const index = roster.brigadeInstances.findIndex((bi) => bi.key === key);
    if (index < 0) return;
    const removed = roster.brigadeInstances[index];
    const name = brigadeLabel(removed, nation.brigades.find((b) => b.id === removed.brigadeTypeId)?.name ?? capital(t.brigade));
    onChange({
      ...roster,
      brigadeInstances: roster.brigadeInstances.filter((bi) => bi.key !== key),
    });
    setUndo({
      message: `${name} removed`,
      restore: (r) => {
        const brigadeInstances = r.brigadeInstances.slice();
        brigadeInstances.splice(Math.min(index, brigadeInstances.length), 0, removed);
        return { ...r, brigadeInstances };
      },
    });
  }

  function handleCloneBrigade(key: string) {
    const source = roster.brigadeInstances.find((bi) => bi.key === key);
    if (!source) return;
    const clone: RosterBrigadeInstance = {
      ...source,
      key: newKey("brigade"),
      // A copy gets the same units but not the same name
      name: undefined,
      // ...nor do its commander, regiments and units
      // ...and a famous general (Edward IV) can't lead twice, so the copy's commander is the plain one
      commanderLine: source.commanderLine
        ? {
            ...source.commanderLine,
            key: newKey("cmd"),
            name: undefined,
            variantLabel: famousOf(nation.units.find((u) => u.id === source.commanderLine!.unitId), source.commanderLine.variantLabel)
              ? defaultVariantLabel(nation.units.find((u) => u.id === source.commanderLine!.unitId)!)
              : source.commanderLine.variantLabel,
          }
        : null,
      slotLines: source.slotLines.map((slot) =>
        slot.map((line) => ({ ...line, key: newKey("unit"), name: undefined }))
      ),
      regimentSlots: source.regimentSlots.map((regSlot) =>
        regSlot
          ? regSlot.map((reg) => ({
              key: newKey("regiment"),
              options: reg.options,
              slotLines: reg.slotLines.map((lines) =>
                lines.map((line) => ({ ...line, key: newKey("unit"), name: undefined }))
              ),
            }))
          : null
      ),
    };
    onChange({ ...roster, brigadeInstances: [...roster.brigadeInstances, clone] });
  }

  function handleCommanderName(instanceKey: string, name: string | undefined) {
    onChange({
      ...roster,
      brigadeInstances: roster.brigadeInstances.map((bi) =>
        bi.key === instanceKey && bi.commanderLine ? { ...bi, commanderLine: { ...bi.commanderLine, name } } : bi
      ),
    });
  }

  function handleCommanderVariant(instanceKey: string, variantLabel: string) {
    onChange({
      ...roster,
      brigadeInstances: roster.brigadeInstances.map((bi) =>
        bi.key === instanceKey && bi.commanderLine
          ? { ...bi, commanderLine: { ...bi.commanderLine, variantLabel } }
          : bi
      ),
    });
  }

  /**
   * The "Attached to" picker under a battery whose brigade attaches its batteries to others (Prussian
   * Army Artillery). Brigades already holding their limit are listed but can't be picked.
   */
  function attachPicker(instance: RosterBrigadeInstance, slotIndex: number, bt: (typeof nation.brigades)[number]) {
    const rule = bt.attachBatteries;
    if (!rule) return undefined;
    const targets = attachTargets(nation, roster.brigadeInstances);
    return function BatteryAttachPicker(line: RosterBrigadeInstance["slotLines"][number][number]) {
      if (!rule.batteryUnitIds.includes(line.unitId)) return null;
      const data = [
        { value: "none", label: "Not attached" },
        ...targets.map((t) => {
          const count = batteriesIn(nation, roster.brigadeInstances, t.key);
          const cap = Math.min(
            rule.maxPerBrigade ?? Infinity,
            nation.brigades.find((b) => b.id === t.brigadeTypeId)?.maxBatteries ?? Infinity
          );
          const full = count >= cap && line.attachedTo !== t.key;
          return {
            value: t.key,
            label: `${brigadeDisplayName(nation, roster, t.key)}${full ? ` (has ${count} batteries)` : ""}`,
            disabled: full,
          };
        }),
      ];
      return (
        <Select
          size="xs"
          mt={6}
          maw={280}
          label="Attached to"
          aria-label={`${capital(t.brigade)} this battery is attached to`}
          data={data}
          value={line.attachedTo && targets.some((t) => t.key === line.attachedTo) ? line.attachedTo : "none"}
          onChange={(v) =>
            handleSlotChange(
              instance.key,
              slotIndex,
              (instance.slotLines[slotIndex] ?? []).map((l) =>
                l.key === line.key ? { ...l, attachedTo: v && v !== "none" ? v : undefined } : l
              )
            )
          }
          allowDeselect={false}
          comboboxProps={{ withinPortal: true }}
          classNames={{ label: "attach-label" }}
        />
      );
    };
  }

  function handleSlotChange(instanceKey: string, slotIndex: number, lines: RosterBrigadeInstance["slotLines"][number]) {
    onChange({
      ...roster,
      brigadeInstances: roster.brigadeInstances.map((bi) => {
        if (bi.key !== instanceKey) return bi;
        const slotLines = bi.slotLines.slice();
        slotLines[slotIndex] = lines;
        return { ...bi, slotLines };
      }),
    });
  }

  function handleRegimentSlotsChange(instanceKey: string, slotIndex: number, regiments: RosterRegimentInstance[]) {
    onChange({
      ...roster,
      brigadeInstances: roster.brigadeInstances.map((bi) => {
        if (bi.key !== instanceKey) return bi;
        const regimentSlots = bi.regimentSlots.slice();
        regimentSlots[slotIndex] = regiments;
        return { ...bi, regimentSlots };
      }),
    });
  }

  // A new regiment starts with the battalions it must have (e.g. 1 Musketeer), as an empty one is
  // never legal; more are added, or swapped, from there
  function handleAddRegiment(instanceKey: string, slotIndex: number, regDef: RegimentDef) {
    const bi = roster.brigadeInstances.find((b) => b.key === instanceKey);
    if (!bi) return;
    const current = bi.regimentSlots[slotIndex] ?? [];
    const newReg: RosterRegimentInstance = {
      key: newKey("regiment"),
      slotLines: regDef.slots.map((sub) => {
        const unit = nation.units.find((u) => u.id === sub.unitIds[0]);
        if (!unit || sub.min <= 0) return [];
        return Array.from({ length: sub.min }, () => ({
          key: newKey("line"),
          unitId: unit.id,
          variantLabel: defaultVariantLabel(unit),
          qty: 1,
        }));
      }),
    };
    handleRegimentSlotsChange(instanceKey, slotIndex, [...current, newReg]);
  }

  function handleRemoveRegiment(instanceKey: string, slotIndex: number, regKey: string, label: string) {
    const bi = roster.brigadeInstances.find((b) => b.key === instanceKey);
    if (!bi) return;
    const current = bi.regimentSlots[slotIndex] ?? [];
    const index = current.findIndex((r) => r.key === regKey);
    if (index < 0) return;
    const removed = current[index];
    handleRegimentSlotsChange(instanceKey, slotIndex, current.filter((r) => r.key !== regKey));
    setUndo({
      message: `${label} removed`,
      // Only if its brigade is still there; otherwise there's nothing to put it back into
      restore: (r) => ({
        ...r,
        brigadeInstances: r.brigadeInstances.map((b) => {
          if (b.key !== instanceKey) return b;
          const regimentSlots = b.regimentSlots.slice();
          const regs = (regimentSlots[slotIndex] ?? []).slice();
          regs.splice(Math.min(index, regs.length), 0, removed);
          regimentSlots[slotIndex] = regs;
          return { ...b, regimentSlots };
        }),
      }),
    });
  }

  function handleRegimentSubSlotChange(
    instanceKey: string,
    slotIndex: number,
    regKey: string,
    subSlotIndex: number,
    lines: RosterBrigadeInstance["slotLines"][number]
  ) {
    const bi = roster.brigadeInstances.find((b) => b.key === instanceKey);
    if (!bi) return;
    const current = (bi.regimentSlots[slotIndex] ?? []).map((reg) => {
      if (reg.key !== regKey) return reg;
      const slotLines = reg.slotLines.slice();
      slotLines[subSlotIndex] = lines;
      return { ...reg, slotLines };
    });
    handleRegimentSlotsChange(instanceKey, slotIndex, current);
  }

  return (
    <Stack gap="xl">
      {!ally && (
      <Stack gap="sm">
        <Title order={2} className="builder-heading">
          {capital(t.armyCommander.split(" ")[0])} command
        </Title>
        {/* Topped with the brigades' rule, a shade darker as it outranks them. No inline warning here: a
            missing commander is just the starting state, and the roster panel already lists it. */}
        <Paper withBorder p="md" radius="md" className="command-card">
          {/* The period comes first: it decides what the commander and brigades below can take */}
          {nation.periods?.length ? (
            <>
              <PeriodPicker
                nation={nation}
                period={roster.period}
                onChange={(period) => onChange({ ...roster, period })}
              />
              <Divider my="md" />
            </>
          ) : null}
          {commandUnits.length > 0 ? (
            <UnitLineEditor
              eligibleUnits={commandUnits}
              lines={roster.commandItems}
              onChange={(lines) => onChange({ ...roster, commandItems: lines })}
              maxTotal={1}
              noPoints={nation.noPoints}
              highlightLabel={t.armyCommander.replace(/\b\w/g, (c) => c.toUpperCase())}
              leading={(line) => (
                <CommanderPortrait art={commanderPortrait(line, nation.units.find((u) => u.id === line.unitId), nation.id)} />
              )}
              // His rating in words, which the picker beside him cuts short
              nameSuffix={(line, afterName) => {
                const unit = nation.units.find((u) => u.id === line.unitId);
                const rating = unit ? commanderRatingText(unit, line.variantLabel, capital(t.rating)) : undefined;
                return rating && <RatingText text={rating} lead={afterName} />;
              }}
              // A famous general from other years only (Lee before 1862) can't be picked
              unitBlocked={(id) => {
                const unit = commandUnits.find((u) => u.id === id);
                return unit ? commanderPeriodBlocked(unit) : null;
              }}
            />
          ) : nation.generalLeadsBrigade ? (
            <GeneralPicker nation={nation} roster={roster} onChange={onChange} />
          ) : (
            <Text size="sm" c="dimmed">
              This army has no separate {t.armyCommander}. Each {t.brigade} below comes with its own.
            </Text>
          )}
        </Paper>
      </Stack>
      )}

      {/* A list whose general leads his own division starts from him, so it has no divisions to show until then */}
      {(ally || !(nation.generalLeadsBrigade && roster.brigadeInstances.length === 0)) && (
      <Stack gap="sm">
        <Group justify="space-between" align="baseline">
          <Title order={ally ? 3 : 2} className="builder-heading">
            {capital(t.brigades)}{" "}
            {roster.brigadeInstances.length > 0 && (
              <Text span c="dimmed" fz="md" ff="body" fw={400}>
                {roster.brigadeInstances.length}
              </Text>
            )}
          </Title>
          {roster.brigadeInstances.length > 1 && (
            <Button
              size="compact-sm"
              variant="subtle"
              onClick={() =>
                setCollapsed(allCollapsed ? new Set() : new Set(roster.brigadeInstances.map((bi) => bi.key)))
              }
            >
              {allCollapsed ? "Expand all" : "Collapse all"}
            </Button>
          )}
        </Group>
        {roster.brigadeInstances.map((instance) => {
          const bt = nation.brigades.find((b) => b.id === instance.brigadeTypeId);
          if (!bt) return null;
          const commanderUnit = bt.commanderUnitId
            ? nation.units.find((u) => u.id === bt.commanderUnitId)
            : undefined;
          return (
            <Paper
              key={instance.key}
              withBorder
              p="md"
              radius="md"
              className="brigade-card"
              id={`brigade-${instance.key}`}
              tabIndex={-1}
              data-collapsed={collapsed.has(instance.key) || undefined}
              data-issues={(issuesByBrigade.get(instance.key)?.errors.length ?? 0) > 0 || undefined}
            >
              <Group justify="space-between" wrap="nowrap">
                {renamingKey === instance.key ? (
                  // Renaming: the title becomes a field. Enter or leaving it saves, Escape cancels, and
                  // an empty name goes back to the brigade's type.
                  <TextInput
                    className="brigade-name-input"
                    aria-label={`Name for this ${bt.name}`}
                    placeholder={bt.name}
                    defaultValue={instance.name ?? ""}
                    maxLength={60}
                    autoFocus
                    onFocus={(e) => e.currentTarget.select()}
                    onBlur={(e) => handleRenameBrigade(instance.key, e.currentTarget.value)}
                    onKeyDown={(e) => {
                      if (e.key === "Enter") e.currentTarget.blur();
                      if (e.key === "Escape") setRenamingKey(null);
                    }}
                    description={`${bt.name} · leave empty to use the type`}
                    style={{ flex: 1, minWidth: 0 }}
                  />
                ) : (
                  /* The title is the fold toggle; the heading wraps the button so it stays a heading */
                  <Title order={3} className="brigade-card-title">
                    <UnstyledButton
                      className="brigade-toggle"
                      onClick={() => toggleCollapsed(instance.key)}
                      aria-expanded={!collapsed.has(instance.key)}
                      aria-controls={`brigade-body-${instance.key}`}
                    >
                      <IconChevronDown size={18} className="brigade-chevron" aria-hidden />
                      <span>
                        {brigadeLabel(instance, bt.name)}{" "}
                        <Text span c="dimmed" fz="sm" ff="body" fw={400}>
                          {/* A named brigade still says what type it is */}
                          {instance.name?.trim() ? `${bt.name} · ` : ""}
                          {nation.noPoints ? unitsText(brigadeUnits(instance)) : `${brigadePoints(instance)} pts`}
                        </Text>
                      </span>
                    </UnstyledButton>
                  </Title>
                )}
                <Group gap={4} wrap="nowrap">
                  <Tooltip label={`Rename this ${t.brigade}`}>
                    <ActionIcon
                      color="brown"
                      variant="subtle"
                      aria-label={`Rename ${brigadeLabel(instance, bt.name)}`}
                      onClick={() => setRenamingKey(instance.key)}
                    >
                      <IconPencil size={16} />
                    </ActionIcon>
                  </Tooltip>
                  {effectiveMax(bt, roster.brigadeInstances) > countByType(roster.brigadeInstances, bt.id) && (
                    <Tooltip label={`Clone this ${t.brigade}`}>
                      <ActionIcon color="brown" variant="subtle" aria-label={`Clone ${brigadeLabel(instance, bt.name)}`} onClick={() => handleCloneBrigade(instance.key)}>
                        <IconCopy size={16} />
                      </ActionIcon>
                    </Tooltip>
                  )}
                  <Tooltip label={`Remove this ${t.brigade}`}>
                    <ActionIcon color="red" variant="subtle" aria-label={`Remove ${brigadeLabel(instance, bt.name)}`} onClick={() => handleRemoveBrigade(instance.key)}>
                      <IconTrash size={16} />
                    </ActionIcon>
                  </Tooltip>
                </Group>
              </Group>
              {/* What breaks the rules in this brigade, shown whether it's open or folded */}
              {(issuesByBrigade.get(instance.key)?.errors.length ?? 0) > 0 && (
                <div className="brigade-issues">
                  <IconAlertTriangle size={15} aria-hidden className="brigade-issues-icon" />
                  <ul>
                    {issuesByBrigade.get(instance.key)!.errors.map((text, i) => (
                      <li key={i}>{text}</li>
                    ))}
                  </ul>
                </div>
              )}
              {/* Where it breaks the rules just as the historical force it came from did: the history, not a mistake */}
              {(issuesByBrigade.get(instance.key)?.historical.length ?? 0) > 0 && (
                <div className="brigade-historical">
                  <span className="brigade-todos-label">As it fought:</span>{" "}
                  {issuesByBrigade.get(instance.key)!.historical.join("; ")}
                </div>
              )}
              {/* What it still needs: only what no slot badge shows while it's open, everything when folded */}
              {(() => {
                const folded = collapsed.has(instance.key);
                const todos = (issuesByBrigade.get(instance.key)?.todos ?? []).filter((t) => folded || !t.onSlot);
                if (todos.length === 0) return null;
                return (
                  <div className="brigade-todos">
                    <span className="brigade-todos-label">Still to add:</span>{" "}
                    {todos.map((t) => t.text.replace(/^Needs at least /, "")).join("; ")}
                  </div>
                );
              })()}

              {collapsed.has(instance.key) &&
                (() => {
                  const summary = brigadeSummary(instance);
                  return (
                    <div className="brigade-summary">
                      {summary.commander && (
                        <Text size="xs" c="brown.6" fs="italic">
                          ★ {summary.commander}
                        </Text>
                      )}
                      {summary.groups.map((g, i) => (
                        <Text size="xs" key={i}>
                          <RegimentFlag src={g.flag} />
                          <Text span size="xs" fw={600}>
                            {g.label}:
                          </Text>{" "}
                          {g.units}
                        </Text>
                      ))}
                      {summary.others && <Text size="xs">{summary.others}</Text>}
                      {summary.empty && (
                        <Text size="xs" c="dimmed">
                          No units yet
                        </Text>
                      )}
                    </div>
                  );
                })()}

              <Collapse expanded={!collapsed.has(instance.key)} id={`brigade-body-${instance.key}`}>
              <div className="brigade-body">
              {bt.note && (
                <Text size="xs" c="dimmed" mb="sm">
                  {bt.note}
                </Text>
              )}

              {commanderUnit && instance.commanderLine && (() => {
                const famous = commanderOf(commanderUnit, instance.commanderLine.variantLabel);
                // His rules without the post's own note ("pick which as his rating"), which the rating already settles
                const famousRules = commanderUnit.variants?.find((v) => v.label === instance.commanderLine!.variantLabel)?.special ?? [];
                // His rating in words, which the picker beside him cuts short
                const ratingText = commanderRatingText(commanderUnit, instance.commanderLine.variantLabel, capital(t.rating));
                return (
                // A plain row between rules, rather than a box within the card
                <div className="commander-row">
                  <Group justify="space-between" wrap="nowrap">
                    <Group gap="sm" wrap="nowrap" style={{ minWidth: 0 }}>
                      <CommanderPortrait art={commanderPortrait(instance.commanderLine, commanderUnit, nation.id)} />
                      {/* The commander's own name, typed in place, e.g. "Generalmajor v. Horn" */}
                      <Text size="sm" style={{ minWidth: 0 }}>
                        <Text span size="sm" fw={600}>
                          {capital(t.brigade)} Commander
                        </Text>{" "}
                        {/* A famous general picked as his rating (Rupert) goes by his own name until one's typed */}
                        <InlineName
                          value={instance.commanderLine.name}
                          placeholder={famous.named ? famous.name : "Add a name"}
                          tone={famous.named ? "default" : "hint"}
                          onChange={(name) => handleCommanderName(instance.key, name)}
                          label={`Name of the ${brigadeLabel(instance, bt.name)} commander`}
                        />
                        {ratingText && <RatingText text={ratingText} lead />}
                        {/* His own rules (Rupert's Headstrong), each kept whole, as on the unit rows */}
                        {famous.named && famousRules.length > 0 && (
                          <Text size="xs" c="dimmed" fs="italic" className="unit-row-special" span display="block">
                            {famousRules.map((rule, i) => (
                              <span key={rule}>
                                {i > 0 && " \u2022 "}
                                <span className="unit-row-rule" data-long={rule.length > 32 || undefined}>
                                  {rule}
                                </span>
                              </span>
                            ))}
                          </Text>
                        )}
                      </Text>
                    </Group>
                    <Group gap={6} wrap="nowrap">
                      {(commanderUnit.variants?.length ?? 0) > 0 ? (
                        <Select
                          size="xs"
                          w={170}
                          data={commanderUnit.variants!
                            // Another period's ratings are left out, unless it's the one chosen (flagged)
                            .filter((v) => !v.periodBlocked || v.label === instance.commanderLine!.variantLabel)
                            .map((v) => {
                              // A famous general already leading another of the army's brigades can't lead this too
                              const taken = famousInUse(nation, roster, instance.commanderLine!.key).has(
                                famousOf(commanderUnit, v.label) ?? ""
                              );
                              // One only the general may be, or that he may not (Once & Future King's kings)
                              const general = instance.key === roster.generalBrigadeKey;
                              // In allies, their first division's leader may be one (Fergus Mór), and anyone may lead it
                              const wrongRole =
                                nation.generalLeadsBrigade &&
                                ((v.role === "general" && !general) || (v.role === "division" && general && !ally));
                              const roleText = wrongRole
                                ? general
                                  ? "not the general"
                                  : ally
                                    ? "leading division only"
                                    : "general only"
                                : "";
                              // A free commander just shows its rating; "(0 pts)" adds nothing
                              const extra = [v.cost && !nation.noPoints ? `${v.cost} pts` : "", v.periodBlocked ?? "", taken ? "already leading" : "", roleText]
                                .filter(Boolean)
                                .join(", ");
                              return {
                                value: v.label,
                                label: extra ? `${v.label} (${extra})` : v.label,
                                disabled: (taken || wrongRole) && v.label !== instance.commanderLine!.variantLabel,
                              };
                            })}
                          value={instance.commanderLine.variantLabel}
                          onChange={(v) => v && handleCommanderVariant(instance.key, v)}
                          allowDeselect={false}
                        />
                      ) : (
                        <Text size="xs">{commanderUnit.name}</Text>
                      )}
                      {unitCost(commanderUnit, instance.commanderLine.variantLabel) > 0 && (
                        <Text size="xs" c="dimmed" w={56} ta="right">
                          {unitCost(commanderUnit, instance.commanderLine.variantLabel)} pts
                        </Text>
                      )}
                    </Group>
                  </Group>
                </div>
                );
              })()}

              <Stack gap="sm">
                {bt.slots.map((slot, slotIndex) => {
                  // Regiment-based slot
                  if (slot.regiment) {
                    const regDef = slot.regiment;
                    const regiments = instance.regimentSlots?.[slotIndex] ?? [];
                    // Another campaign period's slot is hidden, unless the brigade already has some (flagged)
                    if (slot.periodBlocked && regiments.length === 0) return null;
                  const regimentBadge = limitBadge(regiments.length, regDef.min, regDef.max);
                    return (
                      <Stack key={slotIndex} gap="xs">
                        {/* Regiment header row */}
                        <Group justify="space-between">
                          <Group gap="xs">
                            <Text size="sm" fw={600}>{regDef.label}</Text>
                            <Badge size="sm" variant="light" color={regimentBadge.color} tt="none">
                              {regimentBadge.label}
                            </Badge>
                          </Group>

                        </Group>

                        {/* Regiment instances */}
                        {regiments.map((reg, regIdx) => {
                          // Another campaign period's regiment upgrades are hidden, unless the regiment has one
                          const regimentOptions = optionsForRegiment(bt, regDef.slots.flatMap((s) => s.unitIds)).filter(
                            (o) => !o.periodBlocked || reg.options?.includes(o.id)
                          );
                          return (
                          // A rule down the left side, as Fleet marks a group within a section, not a box
                        <div key={reg.key} className="regiment-block">
                            {/* The regiment's name on the left; its points, upgrades (Guard status) and remove on the right,
                                as on each battalion's row */}
                            <Group justify="space-between" align="center" wrap="nowrap" gap="xs" mb="xs">
                              <Text size="sm" fw={600} style={{ minWidth: 0 }}>
                                <InlineName
                                  value={reg.name}
                                  placeholder={`${regDef.label} #${regIdx + 1}`}
                                  onChange={(name) =>
                                    handleRegimentSlotsChange(
                                      instance.key,
                                      slotIndex,
                                      regiments.map((r) => (r.key === reg.key ? { ...r, name } : r))
                                    )
                                  }
                                  label={`Name for ${regDef.label} ${regIdx + 1}`}
                                />
                                {/* A named regiment still says what it is, as a named brigade does */}
                                {reg.name?.trim() && (
                                  <Text span size="xs" c="dimmed" fw={400} className="unit-row-type">
                                    {regDef.label} #{regIdx + 1}
                                  </Text>
                                )}
                              </Text>
                              <Group gap={6} wrap="wrap" justify="flex-end" className="regiment-options" role="group" aria-label={`${regDef.label} ${regIdx + 1} upgrades`}>
                                {regimentOptions.map((o) => {
                                  const blocked = regimentOptionBlocked(o, reg, instance, roster.brigadeInstances);
                                  const chip = (
                                    <Chip
                                      size="xs"
                                      variant="outline"
                                      color="brown"
                                      checked={!!reg.options?.includes(o.id)}
                                      disabled={!!blocked}
                                      onChange={() =>
                                        handleRegimentSlotsChange(
                                          instance.key,
                                          slotIndex,
                                          regiments.map((r) => (r.key === reg.key ? toggleRegimentOption(bt, r, o.id) : r))
                                        )
                                      }
                                    >
                                      {o.label}
                                      {regimentOptionCost(nation, o) && (
                                        <span className="unit-option-cost"> {regimentOptionCost(nation, o)}</span>
                                      )}
                                    </Chip>
                                  );
                                  return blocked ? (
                                    <Tooltip key={o.id} label={blocked} withArrow>
                                      <span tabIndex={0} className="unit-option-blocked">{chip}</span>
                                    </Tooltip>
                                  ) : (
                                    <span key={o.id}>{chip}</span>
                                  );
                                })}
                                <Text size="xs" c="dimmed" ta="right" style={{ whiteSpace: "nowrap" }}>
                                  {reg.slotLines.flat().reduce(
                                    (s, l) => s + lineTotal(nation, l, { bt, regimentOptions: reg.options, free }),
                                    0
                                  )}{" "}
                                  pts
                                </Text>
                                <ActionIcon
                                  color="red"
                                  variant="subtle"
                                  size="sm"
                                  aria-label={`Remove ${regDef.label} ${regIdx + 1}`}
                                  onClick={() => handleRemoveRegiment(instance.key, slotIndex, reg.key, regDef.label)}
                                >
                                  <IconTrash size={14} />
                                </ActionIcon>
                              </Group>
                            </Group>
                            <Stack gap="sm">
                              {regDef.slots.map((subSlot, subSlotIdx) => {
                                const eligibleUnits = nation.units.filter((u) => subSlot.unitIds.includes(u.id));
                                // Per-unit limits only shrink the slot when it takes one type of unit (a Foreign
                                // regiment of Rhinbund drops to 1); otherwise they cap that unit, not the slot
                                const subComputeMax = subSlot.unitLimits && subSlot.singleUnitType
                                  ? (subLines: typeof reg.slotLines[number]) => {
                                      const presentIds = [...new Set(subLines.filter((l) => l.qty > 0).map((l) => l.unitId))];
                                      if (presentIds.length === 0) return subSlot.max;
                                      return Math.max(
                                        ...presentIds.map((id) => {
                                          const lim = subSlot.unitLimits!.find((u) => u.unitId === id);
                                          return lim ? lim.max : subSlot.max;
                                        })
                                      );
                                    }
                                  : undefined;
                                return (
                                  <UnitLineEditor
                                    key={subSlotIdx}
                                    label={subSlot.label}
                                    min={subSlot.min}
                                    max={subSlot.max}
                                    computeMax={subComputeMax}
                                    eligibleUnits={eligibleUnits}
                                    lines={reg.slotLines[subSlotIdx] ?? []}
                                    onChange={(lines) =>
                                      handleRegimentSubSlotChange(instance.key, slotIndex, reg.key, subSlotIdx, lines)
                                    }
                                    brigade={{ nation, bt, instance, regimentOptions: reg.options, army: roster.brigadeInstances, free }}
                                    grouped
                                    unitBlocked={(unitId) =>
                                      unitBlockedInRegimentSlot(
                                        { nation, roster, bt, instance, slotIndex },
                                        subSlot,
                                        reg.slotLines[subSlotIdx] ?? [],
                                        unitId
                                      )
                                    }
                                  />
                                );
                              })}
                            </Stack>
                          </div>
                          );
                        })}

                        {/* Another regiment: a dashed row after the last, greyed with the reason when another
                            rule (the brigade's 3 regiments, 1 Light Regiment per division) says no */}
                        {regiments.length < regDef.max &&
                          (() => {
                            const why = regimentBlockedReason({ nation, roster, bt, instance, slotIndex });
                            return why ? (
                              <div className="add-row" data-blocked>
                                <IconPlus size={14} aria-hidden />
                                <span>Add {regDef.label}</span>
                                <span className="add-row-reason">{why}</span>
                              </div>
                            ) : (
                              <UnstyledButton
                                className="add-row"
                                onClick={() => handleAddRegiment(instance.key, slotIndex, regDef)}
                              >
                                <IconPlus size={14} aria-hidden />
                                <span>Add {regDef.label}</span>
                              </UnstyledButton>
                            );
                          })()}
                      </Stack>
                    );
                  }

                  // Flat slot (no regiment). Another campaign period's slot is hidden unless the brigade
                  // already has some in it (flagged), as is a unit from another period in a slot that's open
                  const slotLines = instance.slotLines[slotIndex] ?? [];
                  if (slot.periodBlocked && slotLines.length === 0) return null;
                  const eligibleUnits = nation.units.filter(
                    (u) =>
                      slot.unitIds.includes(u.id) &&
                      (!unitPeriodBlocked(nation, slot, u.id, roster.period) || slotLines.some((l) => l.unitId === u.id))
                  );
                  const slotMax = slot.maxPerPoints
                    ? Math.floor(armyTotalPoints / slot.maxPerPoints.perPoints)
                    : slot.max;
                  const hasDynamicMax = !!(slot.dynamicUnitLimits || slot.unitLimits);
                  return (
                    <UnitLineEditor
                      key={slotIndex}
                      label={slot.label}
                      min={slot.min}
                      max={slotMax}
                      computeMax={hasDynamicMax ? (lines) => effectiveSlotMax(slot, lines, instance) : undefined}
                      eligibleUnits={eligibleUnits}
                      lines={instance.slotLines[slotIndex] ?? []}
                      onChange={(lines) => handleSlotChange(instance.key, slotIndex, lines)}
                      brigade={{ nation, bt, instance, army: roster.brigadeInstances, free }}
                      extraInfo={attachPicker(instance, slotIndex, bt)}
                      lockedReason={slotLockedReason({ nation, roster, bt, instance, slotIndex }, slot)}
                      unitBlocked={(unitId) =>
                        unitBlockedInSlot(
                          { nation, roster, bt, instance, slotIndex },
                          slot,
                          instance.slotLines[slotIndex] ?? [],
                          unitId
                        )
                      }
                    />
                  );
                })}
              </Stack>
              </div>
              </Collapse>
            </Paper>
          );
        })}

        {/* What fought with the historical force but isn't in it: a unit no list has, or one its list can't take */}
        {missing && missing.length > 0 && (
          <Paper p="md" radius="md" className="brigade-missing">
            <Group gap={8} wrap="nowrap" mb={6}>
              <IconCircleDashed size={18} aria-hidden className="brigade-missing-icon" />
              <Text fw={600} c="brown.8">
                Not in this force
              </Text>
            </Group>
            <Text size="xs" c="brown.8" mb={8}>
              Fought with it, but left out: the lists here don&apos;t have it, or can&apos;t take it in this force.
            </Text>
            <ul className="brigade-missing-list">
              {missing.map((m) => (
                <li key={m.name}>
                  <Text span size="sm" fw={600} c="brown.9">
                    {m.name}
                  </Text>
                  <Text span size="sm" c="brown.9">
                    {" "}
                    · {m.reason}
                  </Text>
                </li>
              ))}
            </ul>
          </Paper>
        )}

        <Paper p="md" radius="md" className="add-brigade">
          <Text fw={600} mb={4}>
            {roster.brigadeInstances.length === 0 ? `Add your first ${t.brigade}` : `Add another ${t.brigade}`}
          </Text>
          <Text size="xs" c="dimmed" mb="sm">
            Each {t.brigade} comes with its own commander. Fill its slots within the limits shown.
          </Text>
          <Group gap="xs" wrap="nowrap">
            <Select
              style={{ flex: 1, minWidth: 0 }}
              aria-label={`${capital(t.brigade)} type`}
              data={brigadeOptions}
              value={pickedBrigadeTypeId}
              onChange={setPickedBrigadeTypeId}
              searchable
              allowDeselect={false}
            />
            <Button leftSection={<IconPlus size={16} />} onClick={handleAddBrigade} disabled={!pickedIsAvailable}>
              Add {t.brigade}
            </Button>
          </Group>
        </Paper>
      </Stack>
      )}

      {undo && (
        <div className="undo-toast" role="status">
          <Notification withBorder withCloseButton onClose={() => setUndo(null)} color="brown">
            <Group justify="space-between" wrap="nowrap" gap="md">
              <Text size="sm">{undo.message}</Text>
              <Button
                size="compact-sm"
                variant="light"
                onClick={() => {
                  onChange(undo.restore(roster));
                  setUndo(null);
                }}
              >
                Undo
              </Button>
            </Group>
          </Notification>
        </div>
      )}
    </Stack>
  );
}

/** A commander's rating, e.g. "Command Rating 9", set off from a name before it ("· Command Rating 9") */
function RatingText({ text, lead }: { text: string; lead: boolean }) {
  return (
    <Text span size="xs" c="dimmed">
      {lead && " \u00b7 "}
      {text}
    </Text>
  );
}

/**
 * For a list whose general leads a division of his own (the Wars of the Roses' Roving Generals): once the side
 * is chosen, pick the general, which makes his division; after that, which division's commander he is
 */
function GeneralPicker({ nation, roster, onChange }: { nation: Nation; roster: RosterState; onChange: (r: RosterState) => void }) {
  const t = termsFor(nation);
  // Which kind of division he leads, where there's a choice (the Perfidious Alliance's, one per list)
  const types = nation.brigades.filter((b) => b.commanderUnitId && !b.periodBlocked);
  const [typeId, setTypeId] = useState<string | null>(null);
  const bt = types.find((b) => b.id === typeId) ?? types[0];
  const commanderUnit = bt && nation.units.find((u) => u.id === bt.commanderUnitId);
  const hasGeneral = roster.brigadeInstances.some((b) => b.key === roster.generalBrigadeKey);

  // The side comes first: it decides which nobles can lead
  if (nation.periodChosenFirst && !roster.period) {
    return (
      <Text size="sm" c="dimmed">
        Choose a {nation.periodWord ?? "period"} above, then the {t.armyCommander}: he leads a {t.brigade} of his own as
        well as the army.
      </Text>
    );
  }

  const who = (bi: RosterBrigadeInstance) => {
    const line = bi.commanderLine;
    const unit = line && nation.units.find((u) => u.id === line.unitId);
    if (!line || !unit) return undefined;
    return line.name?.trim() || commanderOf(unit, line.variantLabel).name;
  };
  const divisions = roster.brigadeInstances.map((bi) => {
    const name = who(bi);
    return { value: bi.key, label: `${brigadeDisplayName(nation, roster, bi.key)}${name ? `: ${name}` : ""}` };
  });
  // The side's nobles, less any already leading one of the army's divisions
  const inUse = famousInUse(nation, roster);
  const generals = (commanderUnit?.variants ?? [])
    // Not a choice the general may not be (Once & Future King's heroes still to roll)
    .filter((v) => !v.periodBlocked && v.role !== "division")
    .map((v) => {
      const taken = inUse.has(famousOf(commanderUnit, v.label) ?? "");
      const extra = [v.cost && !nation.noPoints ? `${v.cost} pts` : "", taken ? "already leading" : ""].filter(Boolean).join(", ");
      return { value: v.label, label: extra ? `${v.label} (${extra})` : v.label, disabled: taken };
    });

  // Picking the general makes his division, first in the list, with him at its head
  const appoint = (variantLabel: string) => {
    if (!bt) return;
    const bi = newBrigadeInstance(nation, bt);
    if (bi.commanderLine) bi.commanderLine = { ...bi.commanderLine, variantLabel };
    onChange({ ...roster, brigadeInstances: [bi, ...roster.brigadeInstances], generalBrigadeKey: bi.key });
  };

  return (
    <Stack gap={6}>
      <Text size="sm" c="dimmed">
        The {t.armyCommander} leads a {t.brigade} of his own as well as the army.
        {hasGeneral ? ` Change who he is on his ${t.brigade} below.` : ` Choosing him adds his ${t.brigade}.`}
      </Text>
      {hasGeneral ? (
        <Select
          size="sm"
          maw={420}
          label={capital(t.armyCommander)}
          data={divisions}
          value={roster.generalBrigadeKey!}
          onChange={(v) => v && onChange({ ...roster, generalBrigadeKey: v })}
          allowDeselect={false}
          comboboxProps={{ withinPortal: true }}
        />
      ) : (
        <>
          {types.length > 1 && (
            <Select
              size="sm"
              maw={420}
              label={`His ${t.brigade}`}
              data={types.map((b) => ({ value: b.id, label: b.name }))}
              value={bt?.id ?? null}
              onChange={setTypeId}
              allowDeselect={false}
              comboboxProps={{ withinPortal: true }}
            />
          )}
          <Select
            size="sm"
            maw={420}
            label={capital(t.armyCommander)}
            placeholder={`Choose the ${t.armyCommander}`}
            data={generals}
            value={null}
            onChange={(v) => v && appoint(v)}
            searchable
            comboboxProps={{ withinPortal: true }}
          />
          {/* A list from before the general was picked this way: one of its divisions' commanders can be him */}
          {divisions.length > 0 && (
            <Select
              size="sm"
              maw={420}
              label={`Or make one of these ${t.brigades}' commanders the ${t.armyCommander}`}
              placeholder={`Choose his ${t.brigade}`}
              data={divisions}
              value={null}
              onChange={(v) => v && onChange({ ...roster, generalBrigadeKey: v })}
              comboboxProps={{ withinPortal: true }}
            />
          )}
        </>
      )}
    </Stack>
  );
}
