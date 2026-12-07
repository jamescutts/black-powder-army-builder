"use client";

import { useState, type ReactNode } from "react";
import { ActionIcon, Badge, Button, Chip, Group, Select, Stack, Text, Tooltip, UnstyledButton } from "@mantine/core";
import { IconLock, IconPlus, IconTrash } from "@tabler/icons-react";
import type { BrigadeType, Nation, UnitEntry } from "@/data/types";
import type { RosterBrigadeInstance, RosterUnitLine } from "@/types/army";
import { commanderOf, defaultVariantLabel, unitCost, variantSelectData } from "@/lib/units";
import { newKey } from "@/lib/id";
import { InlineName } from "@/components/InlineName";
import { limitBadge, shownMax } from "@/lib/limitBadge";
import { optionDelta, optionsForUnit, resolveLine, signedPoints, toggleLineOption, unitOptionBlocked } from "@/lib/options";

interface Props {
  eligibleUnits: UnitEntry[];
  lines: RosterUnitLine[];
  onChange: (lines: RosterUnitLine[]) => void;
  label?: string;
  min?: number;
  max?: number;
  /**
   * Optional callback returning the effective max for the CURRENT contents of this slot.
   * Used for dynamic caps (e.g. regimental artillery "1 per 2 battalions", or Foreign regiment
   * dropping to 1 when Rhinbund is selected). When provided, it overrides the static `max` for
   * the badge display and range check.
   */
  computeMax?: (lines: RosterUnitLine[]) => number | undefined;
  /** Once total qty across all lines reaches this, the picker/add controls are hidden entirely
   * (rather than just disabled) — e.g. capping the free-standing Army Command slot at one commander. */
  maxTotal?: number;
  /** When set (implies maxTotal), the picked line is shown in a highlighted card with this label,
   * matching the Brigade Commander box style, instead of a plain row. */
  highlightLabel?: string;
  /**
   * The brigade the slot belongs to, so each unit can take that brigade's upgrades and downgrades.
   * Without it (the army command slot) units are shown without options.
   */
  brigade?: {
    nation: Nation;
    bt: BrigadeType;
    instance: RosterBrigadeInstance;
    regimentOptions?: string[];
    /** Every brigade in the army, for limits counted army-wide */
    army?: RosterBrigadeInstance[];
    /** The army's free lines, with the points each is credited */
    free?: ReadonlyMap<string, number>;
  };
  /** Marks the slot as one group within a regiment, with a bar of its own down its left side */
  grouped?: boolean;
  /** Anything more to show under a unit's name, e.g. which brigade an army battery is attached to */
  extraInfo?: (line: RosterUnitLine) => ReactNode;
  /** Shown after a single-choice line's name, e.g. a commander's "Command Rating 9"; `afterName` when a name shows before it */
  nameSuffix?: (line: RosterUnitLine, afterName: boolean) => ReactNode;
  /** Shown before a highlighted line (the army commander's portrait) */
  leading?: (line: RosterUnitLine) => ReactNode;
  /**
   * Why one more of a unit can't be added here right now (a per-unit, army-wide or ratio limit), or
   * null if it can. Units it names stay in the picker, greyed out with the reason.
   */
  unitBlocked?: (unitId: string) => string | null;
  /** Why nothing can be added to the slot yet (e.g. it needs 6 battalions first), or null */
  lockedReason?: string | null;
  /** The list has no points (`Nation.noPoints`): costs aren't shown. A brigade's slot knows from its nation. */
  noPoints?: boolean;
}

export function UnitLineEditor({
  eligibleUnits,
  lines,
  onChange,
  label,
  min,
  max,
  computeMax,
  maxTotal,
  highlightLabel,
  brigade,
  grouped,
  extraInfo,
  nameSuffix,
  leading,
  unitBlocked,
  noPoints: noPointsProp,
  lockedReason,
}: Props) {
  const noPoints = noPointsProp ?? brigade?.nation.noPoints ?? false;
  const [pickedUnitId, setPickedUnitId] = useState<string | null>(eligibleUnits[0]?.id ?? null);
  const [pickedVariant, setPickedVariant] = useState<string | undefined>(
    eligibleUnits[0] ? defaultVariantLabel(eligibleUnits[0]) : undefined
  );
  const blockedReason = (id: string) => unitBlocked?.(id) ?? null;
  // A picked unit that's since become unavailable gives way to the first one that isn't
  const firstAvailable = eligibleUnits.find((u) => !blockedReason(u.id));
  const chosen = eligibleUnits.find((u) => u.id === pickedUnitId);
  const pickedUnit = chosen && !blockedReason(chosen.id) ? chosen : firstAvailable;
  // The option picked for it (weapon, battery size), or its first when the fallback unit is showing
  // (and its first allowed one when the list's period has since ruled the picked one out)
  const pickedAllowed = !pickedUnit?.variants?.find((v) => v.label === pickedVariant)?.periodBlocked;
  const variant =
    pickedUnit && pickedUnit.id === pickedUnitId && pickedAllowed
      ? pickedVariant
      : pickedUnit
        ? defaultVariantLabel(pickedUnit)
        : undefined;

  const total = lines.reduce((s, l) => s + l.qty, 0);
  const effectiveMaxValue = shownMax(computeMax ? computeMax(lines) : max);
  const hasConstraint = min !== undefined || effectiveMaxValue !== undefined;
  const atMaxTotal = maxTotal !== undefined && total >= maxTotal;
  // Once the slot is full there's nothing more to add, so the picker goes away
  const isFull = effectiveMaxValue !== undefined && total >= effectiveMaxValue;
  const badge = limitBadge(total, min, effectiveMaxValue);
  // A slot that takes only one kind of unit needs a button, not a one-item dropdown
  const onlyUnit = eligibleUnits.length === 1 ? eligibleUnits[0] : undefined;

  function handlePickUnit(id: string | null) {
    setPickedUnitId(id);
    const u = eligibleUnits.find((x) => x.id === id);
    setPickedVariant(u ? defaultVariantLabel(u) : undefined);
  }

  // Every unit gets a line of its own, so each can take its own upgrades
  function handleAdd() {
    if (!pickedUnit) return;
    onChange([...lines, { key: newKey("line"), unitId: pickedUnit.id, variantLabel: variant, qty: 1 }]);
  }

  // Swapping the army commander for another (a Divisional Commander for Marshal Davout, say)
  function handleSwapUnit(key: string, unitId: string) {
    const u = eligibleUnits.find((x) => x.id === unitId);
    if (!u) return;
    onChange(lines.map((l) => (l.key === key ? { ...l, unitId, variantLabel: defaultVariantLabel(u), options: undefined } : l)));
  }

  function handleRename(key: string, name: string | undefined) {
    onChange(lines.map((l) => (l.key === key ? { ...l, name } : l)));
  }

  function handleVariant(key: string, variantLabel: string) {
    onChange(lines.map((l) => (l.key === key ? { ...l, variantLabel } : l)));
  }

  function handleRemove(key: string) {
    onChange(lines.filter((l) => l.key !== key));
  }

  function handleToggleOption(key: string, optionId: string) {
    if (!brigade) return;
    onChange(lines.map((l) => (l.key === key ? toggleLineOption(brigade.bt, l, optionId) : l)));
  }

  return (
    <Stack gap={6} className={grouped ? "slot-group" : undefined}>
      {(label || hasConstraint) && (
        <Group gap="xs">
          {label && (
            <Text size="sm" fw={600}>
              {label}
            </Text>
          )}
          {hasConstraint && (
            <Badge size="sm" color={badge.color} variant="light" tt="none">
              {badge.label}
            </Badge>
          )}
        </Group>
      )}

      {lines.length > 0 && (
        <Stack gap={0} className="unit-rows">
          {lines.map((line) => {
            const unit = eligibleUnits.find((u) => u.id === line.unitId);
            if (!unit) return null;
            const resolved = brigade
              ? resolveLine(brigade.nation, line, { bt: brigade.bt, regimentOptions: brigade.regimentOptions })
              : null;
            const credit = brigade?.free?.get(line.key) ?? 0;
            const fullCost = (resolved?.cost ?? unitCost(unit, line.variantLabel)) * line.qty;
            const cost = credit ? Math.max(0, fullCost - credit) : fullCost;
            // A famous general picked as the commander's rating (Fairfax) has his own rules, as the roster gives them,
            // and so does an army commander's choice (a Corps Commander's re-rolls)
            const famous = commanderOf(unit, line.variantLabel);
            const special = famous.named || !resolved ? famous.special : (resolved.special ?? unit.special ?? []);
            // Another campaign period's upgrades are hidden, unless this unit already has one (flagged)
            const options = brigade
              ? optionsForUnit(brigade.bt, unit.id).filter((o) => !o.periodBlocked || line.options?.includes(o.id))
              : [];
            const showVariantInName = line.variantLabel && !(maxTotal !== undefined && (unit.variants?.length ?? 0) > 0);
            const name = resolved?.unit.name ?? unit.name;
            // The post's own name shows unless it only repeats the label above ("Overall Commander")
            const showName = name.toLowerCase() !== highlightLabel?.toLowerCase();

            const chips = brigade && options.length > 0 && (
              <Group gap={4} wrap="wrap" className="unit-row-chips" role="group" aria-label={`${name} upgrades`}>
                {options.map((o) => {
                  const active = !!line.options?.includes(o.id);
                  const blocked = unitOptionBlocked(
                    brigade.nation,
                    brigade.bt,
                    o,
                    line,
                    brigade.instance,
                    brigade.regimentOptions,
                    brigade.army
                  );
                  const delta = signedPoints(optionDelta(brigade.nation, o, unit, resolved?.size));
                  const chip = (
                    <Chip
                      size="xs"
                      variant="outline"
                      color="brown"
                      checked={active}
                      disabled={!!blocked}
                      onChange={() => handleToggleOption(line.key, o.id)}
                    >
                      {o.label}
                      {delta && <span className="unit-option-cost"> {delta}</span>}
                    </Chip>
                  );
                  return blocked ? (
                    <Tooltip key={o.id} label={blocked} withArrow multiline maw={240}>
                      {/* A disabled control fires no hover, so the reason hangs on a wrapper */}
                      <span tabIndex={0} className="unit-option-blocked">
                        {chip}
                      </span>
                    </Tooltip>
                  ) : (
                    <span key={o.id}>{chip}</span>
                  );
                })}
              </Group>
            );

            // One line per unit: its name and rules, then its upgrades, points and remove. In a narrow
            // card the upgrades drop to a line of their own under the name.
            const row = (
              <div className={highlightLabel ? "unit-row unit-row-plain" : "unit-row"}>
                <div className="unit-row-info">
                  {maxTotal !== undefined && eligibleUnits.length > 1 ? (
                    // A single-choice slot (the army commander) changes its pick in place
                    <Select
                      size="xs"
                      maw={260}
                      aria-label={highlightLabel ?? "Unit"}
                      data={eligibleUnits.map((u) => ({ value: u.id, label: u.name }))}
                      value={line.unitId}
                      onChange={(v) => v && handleSwapUnit(line.key, v)}
                      allowDeselect={false}
                      searchable
                    />
                  ) : brigade ? (
                    // The unit's own name, typed in place; once it has one, its type follows
                    <Text size="sm" span>
                      <InlineName
                        value={line.name}
                        placeholder={`${name}${showVariantInName ? ` (${line.variantLabel})` : ""}`}
                        onChange={(n) => handleRename(line.key, n)}
                        label={`Name for this ${name}`}
                      />
                      {line.name?.trim() && (
                        <Text span size="xs" c="dimmed" className="unit-row-type">
                          {name}
                          {showVariantInName ? ` (${line.variantLabel})` : ""}
                        </Text>
                      )}
                    </Text>
                  ) : (
                    <Text size="sm" span>
                      {famous.named ? (
                        // A famous general picked as the commander's rating (Fairfax) by his own name, as the roster
                        // has him: the label above already gives his post
                        <Text span size="sm" fw={600}>
                          {famous.name}
                        </Text>
                      ) : (
                        // The post's own name, unless it only repeats the label above ("Overall Commander")
                        showName && name
                      )}
                      {showVariantInName ? ` (${line.variantLabel})` : ""}
                      {nameSuffix?.(line, famous.named || !!showName || !!showVariantInName)}
                    </Text>
                  )}
                  {special.length > 0 && (
                    <Text size="xs" c="dimmed" fs="italic" span className="unit-row-special">
                      {/* Each short rule stays whole when a long list wraps; a sentence-long one (a named
                          commander's, like Wellington's) wraps within itself rather than running off the card */}
                      {special.map((rule, i) => (
                        <span key={rule}>
                          {i > 0 && " \u2022 "}
                          <span className="unit-row-rule" data-long={rule.length > 32 || undefined}>
                            {rule}
                          </span>
                        </span>
                      ))}
                    </Text>
                  )}
                  {extraInfo?.(line)}
                </div>
                {chips}
                <Group gap={4} wrap="nowrap" className="unit-row-meta">
                  {maxTotal !== undefined && (unit.variants?.length ?? 0) > 0 && (
                    <VariantSelect
                      w={150}
                      aria-label={`${unit.name} option`}
                      data={variantSelectData(unit, line.variantLabel, noPoints)}
                      value={line.variantLabel}
                      onChange={(v) => handleVariant(line.key, v)}
                    />
                  )}
                  {/* An Epic Battles unit's stands: how many to put on the table */}
                  {resolved?.stands !== undefined && (
                    <Text size="xs" c="dimmed" className="unit-row-stands" title="Stands (bases)">
                      {resolved.stands} {resolved.stands === 1 ? "stand" : "stands"}
                    </Text>
                  )}
                  {!noPoints && (
                  <Text size="xs" c="dimmed" w={48} ta="right">
                    {credit > 0 ? (
                      <Tooltip
                        label={`${brigade?.nation.freeUnits?.label ?? "Free unit"}: the unit is free${cost > 0 ? "; its upgrades are paid for" : ""}`}
                        withArrow
                      >
                        <span className="unit-free">{cost > 0 ? `${cost} pts` : "Free"}</span>
                      </Tooltip>
                    ) : (
                      `${cost} pts`
                    )}
                  </Text>
                  )}
                  <ActionIcon
                    color="red"
                    variant="subtle"
                    size="sm"
                    aria-label={`Remove ${name}`}
                    onClick={() => handleRemove(line.key)}
                  >
                    <IconTrash size={14} />
                  </ActionIcon>
                </Group>
              </div>
            );

            if (!highlightLabel) return <div key={line.key}>{row}</div>;

            return (
              // Labelled like the brigade commanders' rows, without a box of its own inside the card
              <Stack key={line.key} gap={4}>
                {/* His own name, typed in place beside his post, as a brigade commander's is */}
                <Text size="sm">
                  <Text span size="sm" fw={600}>
                    {highlightLabel}
                  </Text>{" "}
                  <InlineName
                    value={line.name}
                    placeholder="Add a name"
                    tone="hint"
                    onChange={(n) => handleRename(line.key, n)}
                    label={`Name of the ${highlightLabel.toLowerCase()}`}
                  />
                </Text>
                <Group gap="sm" wrap="nowrap" align="flex-start">
                  {leading?.(line)}
                  <div style={{ flex: 1, minWidth: 0 }}>{row}</div>
                </Group>
              </Stack>
            );
          })}
        </Stack>
      )}

      {/* Adding: a dashed row at the foot of the group, the same "space waiting to be filled" as the
          Add another brigade box, smaller. When nothing can be added yet, the row stays, greyed, and
          says why. */}
      {!atMaxTotal && !isFull && (() => {
        if (lockedReason) {
          return (
            <div className="add-row" data-blocked>
              <IconLock size={13} aria-hidden />
              <span>{lockedReason}</span>
            </div>
          );
        }
        const pickedRules =
          pickedUnit?.special?.length && !lines.some((l) => l.unitId === pickedUnit.id)
            ? pickedUnit.special.join(" \u2022 ")
            : null;

        // One kind of unit with no options to choose: the whole row is the button
        if (onlyUnit && !(onlyUnit.variants?.length ?? 0)) {
          return pickedUnit ? (
            <UnstyledButton className="add-row" onClick={handleAdd}>
              <IconPlus size={14} aria-hidden />
              <span className="add-unit-label">Add {onlyUnit.name}</span>
              {pickedRules && <span className="add-row-rules">{pickedRules}</span>}
            </UnstyledButton>
          ) : (
            <div className="add-row" data-blocked>
              <IconPlus size={14} aria-hidden />
              <span className="add-unit-label">Add {onlyUnit.name}</span>
              <span className="add-row-reason">{blockedReason(onlyUnit.id)}</span>
            </div>
          );
        }

        return (
          <div className="add-row add-row-picker">
            <Group gap={6} wrap="nowrap" style={{ flex: 1, minWidth: 0 }}>
              {onlyUnit ? (
                <>
                  <Text size="xs" fw={600} className="add-unit-label">
                    {onlyUnit.name}
                  </Text>
                  <VariantSelect
                    w={170}
                    aria-label={`${onlyUnit.name} option`}
                    data={variantSelectData(onlyUnit, undefined, noPoints)}
                    value={variant}
                    onChange={setPickedVariant}
                  />
                </>
              ) : (
                <>
                  <Select
                    size="xs"
                    style={{ flex: 1, minWidth: 0 }}
                    placeholder="Choose unit"
                    aria-label={label ? `${label}: unit` : "Unit"}
                    data={eligibleUnits.map((u) => {
                      const why = blockedReason(u.id);
                      return { value: u.id, label: why ? `${u.name} (${why})` : u.name, disabled: !!why };
                    })}
                    value={pickedUnit?.id ?? null}
                    onChange={handlePickUnit}
                    searchable
                    allowDeselect={false}
                  />
                  {pickedUnit && (pickedUnit.variants?.length ?? 0) > 0 && (
                    <VariantSelect
                      w={150}
                      aria-label={`${pickedUnit.name} option`}
                      data={variantSelectData(pickedUnit, undefined, noPoints)}
                      value={variant}
                      onChange={(v) => {
                        // Choosing an option for the fallback unit makes it the picked one
                        setPickedUnitId(pickedUnit.id);
                        setPickedVariant(v);
                      }}
                    />
                  )}
                </>
              )}
              <Button size="xs" variant="light" leftSection={<IconPlus size={14} />} onClick={handleAdd} disabled={!pickedUnit}>
                Add
              </Button>
            </Group>
            {!pickedUnit ? (
              <span className="add-row-reason add-row-below">
                {onlyUnit ? blockedReason(onlyUnit.id) : "Nothing more can be added here right now"}
              </span>
            ) : (
              pickedRules && <span className="add-row-rules add-row-below">{pickedRules}</span>
            )}
          </div>
        );
      })()}
    </Stack>
  );
}

/**
 * A unit's priced choices (a commander's Staff Rating, a battery's size) as a Select, or just the one as text
 * when there's nothing to choose between, as for a famous general with a single rating (Lee after 1863)
 */
function VariantSelect({
  data,
  value,
  onChange,
  ...rest
}: {
  data: { value: string; label: string }[];
  value: string | undefined;
  onChange: (value: string) => void;
  w?: number;
  "aria-label": string;
}) {
  if (data.length === 1) {
    return (
      <Text size="xs" className="variant-fixed">
        {data[0].value}
      </Text>
    );
  }
  return (
    <Select size="xs" data={data} value={value} onChange={(v) => v && onChange(v)} allowDeselect={false} {...rest} />
  );
}
