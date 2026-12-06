"use client";

import { useState } from "react";
import {
  ActionIcon,
  Anchor,
  Badge,
  Button,
  Checkbox,
  Collapse,
  Divider,
  Group,
  List,
  NumberInput,
  Paper,
  SegmentedControl,
  Select,
  Stack,
  Table,
  Text,
  TextInput,
  Title,
  Tooltip,
  UnstyledButton,
} from "@mantine/core";
import {
  IconAlertTriangle,
  IconChevronDown,
  IconCircleCheck,
  IconListCheck,
  IconMinus,
  IconPlus,
  IconTrash,
} from "@tabler/icons-react";
import type { AntaresList, AntaresUnit, Nation } from "@/data/types";
import type { AntaresRoster, AntaresRosterUnit, RosterState } from "@/types/army";
import { newKey } from "@/lib/id";
import {
  antaresIssues,
  antaresTotal,
  antaresUnitCost,
  countLabel,
  FORCE_SIZES,
  forceLevel,
  grantedOptions,
  limitedChoiceMax,
  limitLabel,
  optionSplit,
  optionsTotal,
  unitMax,
  unitOf,
  upgradeBlocked,
  upgradeMax,
  upgradeOf,
} from "@/lib/antares";

interface Props {
  nation: Nation;
  roster: RosterState;
  onChange: (roster: RosterState) => void;
}

const STATS = ["M", "Ag", "Acc", "Str", "Res", "Init", "Co"];

/** The army's Antares part, and a way to change it within the whole roster */
function useArmy({ nation, roster, onChange }: Props) {
  const list = nation.antares!;
  const army = roster.antares!;
  const set = (next: Partial<AntaresRoster>) => onChange({ ...roster, antares: { ...army, ...next } });
  return { list, army, set };
}

/**
 * The Antares builder: the game's selector and size, then the faction's units under the list's headings, each with
 * the squads taken of it and their upgrades. Antares has no brigades, so this stands in for the brigade board.
 */
export function AntaresBoard(props: Props) {
  const { list, army, set } = useArmy(props);
  const fl = forceLevel(army.size);
  const selector = list.selectors.find((s) => s.id === army.selector) ?? list.selectors[0];
  const sizeLabel = FORCE_SIZES.find((f) => f.points === army.size)?.label;

  const addUnit = (unit: AntaresUnit) =>
    set({ units: [...army.units, { key: newKey("squad"), unitId: unit.id, upgrades: {} }] });
  const updateUnit = (key: string, next: Partial<AntaresRosterUnit>) =>
    set({ units: army.units.map((l) => (l.key === key ? { ...l, ...next } : l)) });
  const removeUnit = (key: string) => set({ units: army.units.filter((l) => l.key !== key) });

  return (
    <Stack gap="lg">
      <Paper withBorder radius="md" p="md">
        <Stack gap="sm">
          <Group justify="space-between" align="flex-end" wrap="wrap" gap="md">
            <Stack gap={4}>
              <Text size="sm" fw={500}>
                Selector
              </Text>
              <SegmentedControl
                value={army.selector}
                onChange={(selector) => set({ selector })}
                data={list.selectors.map((s) => ({ value: s.id, label: s.name }))}
                color="brown"
              />
            </Stack>
            <Group gap="xs" align="flex-end" wrap="nowrap">
              <Select
                label="Game size"
                size="sm"
                w={190}
                data={[
                  ...FORCE_SIZES.map((f) => ({ value: String(f.points), label: `${f.label} (${f.points})` })),
                  ...(sizeLabel ? [] : [{ value: String(army.size), label: `${army.size} points` }]),
                ]}
                value={String(army.size)}
                onChange={(v) => v && set({ size: Number(v) })}
                allowDeselect={false}
              />
              <NumberInput
                label="Points"
                size="sm"
                w={90}
                min={30}
                max={1000}
                step={5}
                value={army.size}
                onChange={(v) => typeof v === "number" && v > 0 && set({ size: Math.min(1000, Math.round(v)) })}
              />
              <Tooltip label="Force Level, set by the game's size" withArrow>
                <Badge size="xl" variant="light" color="brown" h={36}>
                  FL{fl}
                </Badge>
              </Tooltip>
            </Group>
          </Group>
          <Text size="sm" c="dimmed">
            {selector.blurb} Core units: at least {fl + selector.core.extra} from{" "}
            {selector.core.unitIds.map((id) => unitOf(list, id)?.name ?? id).join(", ")}.
          </Text>
        </Stack>
      </Paper>

      {list.sections.map((section) => (
        <Stack key={section} gap="sm">
          <Title order={2} className="builder-heading">
            {section.charAt(0).toUpperCase() + section.slice(1)}
          </Title>
          {list.units
            .filter((u) => u.section === section)
            .map((unit) => (
              <UnitCard
                key={unit.id}
                list={list}
                army={army}
                unit={unit}
                onAdd={() => addUnit(unit)}
                onUpdate={updateUnit}
                onRemove={removeUnit}
              />
            ))}
        </Stack>
      ))}

      <Text size="xs" c="dimmed">
        From the Antares 2 army list, v{list.version}, free from{" "}
        <Anchor href={list.sourceUrl} target="_blank" rel="noreferrer" c="brown.7" inherit>
          Antares Nexus
        </Anchor>
        .
      </Text>
    </Stack>
  );
}

function UnitCard({
  list,
  army,
  unit,
  onAdd,
  onUpdate,
  onRemove,
}: {
  list: AntaresList;
  army: AntaresRoster;
  unit: AntaresUnit;
  onAdd: () => void;
  onUpdate: (key: string, next: Partial<AntaresRosterUnit>) => void;
  onRemove: (key: string) => void;
}) {
  const [profileOpen, setProfileOpen] = useState(false);
  const fl = forceLevel(army.size);
  const lines = army.units.filter((l) => l.unitId === unit.id);
  const max = unitMax(list, army, unit);
  const isCore = list.selectors.find((s) => s.id === army.selector)?.core.unitIds.includes(unit.id);
  const limit = limitLabel(list, army.selector, unit);
  // Why it can't be added (more), when it can't
  const blocked =
    unit.minFL && fl < unit.minFL
      ? `FL${unit.minFL}+ only`
      : limit === "None"
        ? `Not in a ${list.selectors.find((s) => s.id === army.selector)?.name}`
        : lines.length >= max
          ? max === 0
            ? `Only ${limit.replace("0–", "")}`
            : `${max} is the most at FL${fl}`
          : null;

  return (
    <Paper withBorder radius="md" p="sm" className="antares-unit" data-taken={lines.length > 0 || undefined}>
      <Group justify="space-between" wrap="nowrap" align="flex-start" gap="sm">
        <Stack gap={2} style={{ minWidth: 0 }}>
          <Group gap={6} wrap="wrap" align="center">
            <UnstyledButton onClick={() => setProfileOpen((o) => !o)} aria-expanded={profileOpen} className="antares-unit-toggle">
              <Text fw={600}>{unit.name}</Text>
              <IconChevronDown size={16} className="antares-chevron" data-open={profileOpen || undefined} aria-hidden />
            </UnstyledButton>
            {isCore && (
              <Badge size="xs" variant="filled" color="brown">
                Core
              </Badge>
            )}
            {unit.limitedChoice && (
              <Badge size="xs" variant="light" color="orange">
                Limited Choice
              </Badge>
            )}
            {unit.unique && (
              <Badge size="xs" variant="light" color="grape">
                Unique
              </Badge>
            )}
            {unit.minFL && (
              <Badge size="xs" variant="light" color="gray">
                FL{unit.minFL}+
              </Badge>
            )}
          </Group>
          <Text size="xs" c="dimmed">
            {unit.type} · {unit.cost} pts · {limit === "None" ? "not in this selector" : limit}
          </Text>
        </Stack>
        <Tooltip label={blocked} disabled={!blocked} withArrow>
          <Button
            size="xs"
            variant="light"
            color="brown"
            leftSection={<IconPlus size={14} />}
            onClick={onAdd}
            disabled={!!blocked}
            style={{ flexShrink: 0 }}
          >
            Add{lines.length > 0 && ` (${lines.length})`}
          </Button>
        </Tooltip>
      </Group>

      <Collapse expanded={profileOpen}>
        <Profile unit={unit} />
      </Collapse>

      {lines.map((line, i) => (
        <SquadEditor
          key={line.key}
          list={list}
          army={army}
          unit={unit}
          line={line}
          index={i}
          onUpdate={(next) => onUpdate(line.key, next)}
          onRemove={() => onRemove(line.key)}
        />
      ))}
    </Paper>
  );
}

/** A unit's models with their stats, special rules and kit, as the list prints its complement */
function Profile({ unit }: { unit: AntaresUnit }) {
  return (
    <Stack gap={6} mt="xs">
      <Table.ScrollContainer minWidth={520}>
        <Table striped withTableBorder fz="xs" verticalSpacing={4} horizontalSpacing={6}>
          <Table.Thead>
            <Table.Tr>
              <Table.Th>Model</Table.Th>
              {STATS.map((s) => (
                <Table.Th key={s} ta="center">
                  {s}
                </Table.Th>
              ))}
              <Table.Th>Special</Table.Th>
            </Table.Tr>
          </Table.Thead>
          <Table.Tbody>
            {unit.models.map((m, i) => (
              <Table.Tr key={i}>
                <Table.Td>
                  <Text size="xs" fw={500}>
                    {m.count} × {m.name}
                  </Text>
                  {m.gear && (
                    <Text size="xs" c="dimmed">
                      {m.gear}
                    </Text>
                  )}
                </Table.Td>
                {STATS.map((s, j) => (
                  <Table.Td key={s} ta="center">
                    {m.stats?.[j] ?? "–"}
                  </Table.Td>
                ))}
                <Table.Td>{m.special?.join(", ") ?? "–"}</Table.Td>
              </Table.Tr>
            ))}
          </Table.Tbody>
        </Table>
      </Table.ScrollContainer>
      {unit.notes?.map((n) => (
        <Text key={n} size="xs" c="dimmed">
          {n}
        </Text>
      ))}
    </Stack>
  );
}

/** One squad taken: its name, upgrades and points */
function SquadEditor({
  list,
  army,
  unit,
  line,
  index,
  onUpdate,
  onRemove,
}: {
  list: AntaresList;
  army: AntaresRoster;
  unit: AntaresUnit;
  line: AntaresRosterUnit;
  index: number;
  onUpdate: (next: Partial<AntaresRosterUnit>) => void;
  onRemove: () => void;
}) {
  const fl = forceLevel(army.size);
  const setUpgrade = (id: string, n: number) => {
    const upgrades = { ...line.upgrades, [id]: n };
    if (n <= 0) delete upgrades[id];
    // Dropping an upgrade drops those that need it, e.g. the M407's turrets with the M407
    for (const u of unit.upgrades ?? []) if (u.requires === id && n <= 0) delete upgrades[u.id];
    onUpdate({ upgrades });
  };
  const issues = antaresIssues(list, army).filter((i) => i.key === line.key);

  return (
    <div className="antares-squad">
      <Group justify="space-between" wrap="nowrap" gap="xs">
        <TextInput
          size="xs"
          variant="unstyled"
          className="antares-squad-name"
          aria-label={`Name for ${unit.name} ${index + 1}`}
          placeholder={`${unit.name} ${index + 1}`}
          maxLength={60}
          value={line.name ?? ""}
          onChange={(e) => onUpdate({ name: e.currentTarget.value || undefined })}
          style={{ flex: 1, minWidth: 0 }}
        />
        <Group gap={6} wrap="nowrap">
          <Text size="sm" fw={600}>
            {antaresUnitCost(unit, line)} pts
          </Text>
          <ActionIcon variant="subtle" color="red" onClick={onRemove} aria-label={`Remove ${line.name || unit.name}`}>
            <IconTrash size={16} />
          </ActionIcon>
        </Group>
      </Group>
      {(unit.upgrades?.length ?? 0) > 0 && (
        <Stack gap={4} mt={4}>
          {unit.upgrades!.map((u) => {
            const taken = line.upgrades?.[u.id] ?? 0;
            const why = upgradeBlocked(list, army, unit, line, u);
            const max = upgradeMax(u, fl);
            const price = u.cost === 0 ? "free" : `${u.cost} pt${u.cost === 1 ? "" : "s"}${max > 1 ? " each" : ""}`;
            if (max <= 1 && (u.max === undefined || u.max === 1)) {
              return (
                <Checkbox
                  key={u.id}
                  size="xs"
                  color="brown"
                  checked={taken > 0}
                  disabled={!!why && taken === 0}
                  onChange={(e) => setUpgrade(u.id, e.currentTarget.checked ? 1 : 0)}
                  label={
                    <Text size="xs" span>
                      {u.label} <Text span c="dimmed" size="xs">({price}{why && taken === 0 ? ` · ${why}` : ""})</Text>
                    </Text>
                  }
                />
              );
            }
            return (
              <Group key={u.id} gap={6} wrap="nowrap">
                <ActionIcon
                  size="sm"
                  variant="default"
                  onClick={() => setUpgrade(u.id, taken - 1)}
                  disabled={taken === 0}
                  aria-label={`One fewer ${u.label}`}
                >
                  <IconMinus size={12} />
                </ActionIcon>
                <Text size="xs" fw={600} w={14} ta="center">
                  {taken}
                </Text>
                <ActionIcon
                  size="sm"
                  variant="default"
                  onClick={() => setUpgrade(u.id, taken + 1)}
                  disabled={taken >= max || (!!why && taken === 0)}
                  aria-label={`One more ${u.label}`}
                >
                  <IconPlus size={12} />
                </ActionIcon>
                <Text size="xs">
                  {u.label}{" "}
                  <Text span c="dimmed" size="xs">
                    (0–{u.max === undefined ? 1 : typeof u.max === "number" ? u.max : `${countLabel(u.max)} = ${max}`}, {price}
                    {why && taken === 0 ? ` · ${why}` : ""})
                  </Text>
                </Text>
              </Group>
            );
          })}
        </Stack>
      )}
      {issues.length > 0 && (
        <Text size="xs" c="red.8" mt={4}>
          {issues.map((i) => i.message).join(" ")}
        </Text>
      )}
    </div>
  );
}

/** The army's Army Options: how many of each, the free ones a unit gives counted first */
function ArmyOptions(props: Props) {
  const { list, army, set } = useArmy(props);
  const fl = forceLevel(army.size);
  const granted = grantedOptions(list, army);
  const cap = Math.floor(army.size / 10);
  const spent = optionsTotal(list, army);
  return (
    <div className="roster-group">
      <Group justify="space-between">
        <Text size="sm" fw={600}>
          Army Options
        </Text>
        <Text size="xs" c={spent > cap ? "red.8" : "dimmed"}>
          {spent} of {cap} pts (10%)
        </Text>
      </Group>
      <Stack gap={4} mt={4}>
        {list.armyOptions.map((o) => {
          const free = granted[o.id] ?? 0;
          const stored = army.options?.[o.id] ?? 0;
          // Free ones a unit gives are always counted, and can't be taken away here
          const taken = Math.max(stored, Math.min(free, optionSplit(o, 0, free, fl).max));
          const { max } = optionSplit(o, taken, free, fl);
          const setTaken = (n: number) => set({ options: { ...army.options, [o.id]: Math.max(0, n) } });
          return (
            <Group key={o.id} gap={6} wrap="nowrap" align="flex-start">
              <ActionIcon
                size="sm"
                variant="default"
                onClick={() => setTaken(taken - 1)}
                disabled={taken <= Math.min(free, max)}
                aria-label={`One fewer ${o.name}`}
              >
                <IconMinus size={12} />
              </ActionIcon>
              <Text size="xs" fw={600} w={14} ta="center">
                {taken}
              </Text>
              <ActionIcon
                size="sm"
                variant="default"
                onClick={() => setTaken(taken + 1)}
                disabled={taken >= max}
                aria-label={`One more ${o.name}`}
              >
                <IconPlus size={12} />
              </ActionIcon>
              <Stack gap={0} style={{ minWidth: 0 }}>
                <Text size="xs" fw={500}>
                  {o.name}{" "}
                  <Text span size="xs" c="dimmed" fw={400}>
                    ({o.per ? `${o.per} for ${o.cost} pt` : `${o.cost} pt${o.cost === 1 ? "" : "s"}`}, max {max}
                    {free > 0 && `, ${Math.min(free, max)} free`})
                  </Text>
                </Text>
                <Text size="xs" c="dimmed">
                  {o.summary}
                </Text>
              </Stack>
            </Group>
          );
        })}
      </Stack>
    </div>
  );
}

/** The Antares roster card: the army's name, its squads with their points, Army Options and the list's checks */
export function AntaresRosterPanel({ nation, roster, onChange, onRename }: Props & { onRename: (name: string) => void }) {
  const { list, army } = useArmy({ nation, roster, onChange });
  const fl = forceLevel(army.size);
  const total = antaresTotal(list, army);
  const issues = antaresIssues(list, army);
  const errors = issues.filter((i) => i.level === "error");
  const todos = issues.filter((i) => i.level === "todo");
  const selector = list.selectors.find((s) => s.id === army.selector);
  const limited = army.units.filter((l) => unitOf(list, l.unitId)?.limitedChoice).length;

  return (
    <Paper withBorder p="md" radius="md" className="roster-card" data-issues={errors.length > 0 || undefined}>
      <Group justify="space-between" align="flex-start" wrap="nowrap" mb="sm">
        <Stack gap={0} style={{ minWidth: 0 }}>
          <TextInput
            variant="unstyled"
            className="army-name-input"
            aria-label="Army name"
            placeholder="Name your army"
            maxLength={60}
            value={roster.armyName}
            onChange={(e) => onRename(e.currentTarget.value)}
          />
          <Text size="xs" c="dimmed">
            {nation.name} · {selector?.name} · FL{fl}
          </Text>
        </Stack>
        <Badge size="xl" variant="filled" color={total > army.size ? "red" : "brown"} style={{ flexShrink: 0 }}>
          {total}/{army.size}
        </Badge>
      </Group>

      <Stack gap="sm">
        {army.units.length === 0 ? (
          <Text c="dimmed" size="sm">
            No units yet. Start with your core units: {selector?.core.unitIds.map((id) => unitOf(list, id)?.name).join(", ")}.
          </Text>
        ) : (
          <div className="roster-group">
            <Group justify="space-between">
              <Text size="sm" fw={600}>
                Units
              </Text>
              <Text size="xs" c="dimmed">
                {army.units.length} units · {limited}/{limitedChoiceMax(army)} Limited Choice
              </Text>
            </Group>
            <Stack gap={2}>
              {army.units.map((line) => {
                const unit = unitOf(list, line.unitId);
                if (!unit) return null;
                const ups = Object.entries(line.upgrades ?? {})
                  .filter(([, n]) => n > 0)
                  .map(([id, n]) => `${n > 1 ? `${n}× ` : ""}${upgradeOf(unit, id)?.label ?? id}`);
                return (
                  <Group key={line.key} justify="space-between" wrap="nowrap" gap="xs" align="flex-start">
                    <Text size="xs" style={{ minWidth: 0 }}>
                      {line.name?.trim() || unit.name}
                      {line.name?.trim() && <Text span c="dimmed" size="xs"> · {unit.name}</Text>}
                      {ups.length > 0 && (
                        <Text span c="dimmed" size="xs">
                          {" "}
                          ({ups.join("; ")})
                        </Text>
                      )}
                    </Text>
                    <Text size="xs" c="dimmed" style={{ flexShrink: 0 }}>
                      {antaresUnitCost(unit, line)}
                    </Text>
                  </Group>
                );
              })}
            </Stack>
          </div>
        )}
        <ArmyOptions nation={nation} roster={roster} onChange={onChange} />
      </Stack>

      <Divider my="sm" />
      <Group justify="space-between">
        <Text size="sm" c="dimmed">
          {army.size - total >= 0 ? `${army.size - total} pts to spend` : `${total - army.size} pts over`}
        </Text>
        <Text fw={700}>{total} pts total</Text>
      </Group>

      {errors.length === 0 && todos.length === 0 && (
        <div className="roster-status" data-state="ok">
          <Group gap={6} wrap="nowrap">
            <IconCircleCheck size={16} aria-hidden />
            <Text size="sm">Within the {selector?.name}&apos;s limits</Text>
          </Group>
        </div>
      )}
      {errors.length > 0 && (
        <div className="roster-status" data-state="error">
          <Group gap={6} wrap="nowrap" mb={4}>
            <IconAlertTriangle size={16} aria-hidden />
            <Text size="sm" fw={600}>
              {errors.length === 1 ? "1 thing to fix" : `${errors.length} things to fix`}
            </Text>
          </Group>
          <List size="xs" spacing={2} className="roster-status-list">
            {errors.map((i, idx) => (
              <List.Item key={idx}>{i.message}</List.Item>
            ))}
          </List>
        </div>
      )}
      {todos.length > 0 && (
        <div className="roster-status" data-state="todo">
          <Group gap={6} wrap="nowrap" mb={4}>
            <IconListCheck size={16} aria-hidden />
            <Text size="sm" fw={600}>
              Still to add
            </Text>
          </Group>
          <List size="xs" spacing={2} className="roster-status-list">
            {todos.map((i, idx) => (
              <List.Item key={idx}>{i.message}</List.Item>
            ))}
          </List>
        </div>
      )}
    </Paper>
  );
}
