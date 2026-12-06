"use client";

import { ActionIcon, Group, Paper, Select, Stack, Text, Title, Tooltip } from "@mantine/core";
import { IconTrash } from "@tabler/icons-react";
import type { Nation } from "@/data/types";
import type { RosterAllyContingent, RosterState } from "@/types/army";
import { getNation } from "@/data";
import { allyChoices, allyNation, allyRoster, allyRuleFor, allyRuleText } from "@/lib/allies";
import { defaultPeriod, rosterFlag } from "@/lib/periods";
import { rosterTotal } from "@/lib/points";
import { newKey } from "@/lib/id";
import { BrigadeBoard } from "./BrigadeBoard";
import { PeriodPicker } from "./PeriodPicker";

/**
 * The army's allied contingents, below its own brigades: each another list's brigades, built with that list's
 * choices, for books that let an army take them (Once and Future King's "up to half of the divisions").
 */
export function AlliedContingents({
  nation,
  roster,
  onChange,
}: {
  nation: Nation;
  roster: RosterState;
  onChange: (roster: RosterState) => void;
}) {
  const choices = allyChoices(nation);
  if (choices.length === 0) return null;
  const allies = roster.allies ?? [];
  const rules = nation.alliesRules ?? [];

  const setAllies = (next: RosterAllyContingent[]) => onChange({ ...roster, allies: next.length ? next : undefined });
  const update = (c: RosterAllyContingent) => setAllies(allies.map((a) => (a.key === c.key ? c : a)));

  // A list already in the army isn't offered again; under a rule for "any one allied list", nor are others
  const oneListOnly = rules.some((r) => !r.nationIds?.length && r.note && /\b(one|single)\b/i.test(r.note));
  const options = choices.map((n) => {
    const already = allies.some((a) => a.nationId === n.id);
    const another = oneListOnly && !allyRuleFor(nation, n.id)?.nationIds?.length && allies.some((a) => a.nationId !== n.id);
    const reason = already ? "already allied" : another ? "one allied list only" : "";
    return { value: n.id, label: reason ? `${n.name} (${reason})` : n.name, disabled: !!reason };
  });

  function add(id: string | null) {
    const ally = id ? getNation(id) : undefined;
    if (!ally) return;
    // In the army's own period where the ally shares it (one age of Britain), else the ally's first
    const period =
      roster.period && ally.periods?.some((p) => p.id === roster.period) ? roster.period : defaultPeriod(ally);
    setAllies([...allies, { key: newKey("ally"), nationId: ally.id, period, brigadeInstances: [] }]);
  }

  return (
    <Stack gap="sm" className="allied-contingents">
      <Title order={2} className="builder-heading">
        Allies{" "}
        {allies.length > 0 && (
          <Text span c="dimmed" fz="md" ff="body" fw={400}>
            {allies.length}
          </Text>
        )}
      </Title>
      {rules.map((rule, i) => (
        <Text key={i} size="sm" c="dimmed">
          {allyRuleText(rule)}
        </Text>
      ))}

      {allies.map((contingent) => {
        const base = getNation(contingent.nationId);
        const ally = allyNation(contingent);
        if (!base || !ally) return null;
        const own = allyRoster(contingent);
        const flag = rosterFlag(base, own);
        return (
          <Paper key={contingent.key} withBorder p="md" radius="md" className="ally-card">
            <Stack gap="md">
              <Group justify="space-between" wrap="nowrap">
                <Group gap="xs" wrap="nowrap">
                  {flag && (
                    <img src={flag} alt="" width={24} height={16} style={{ objectFit: "cover", borderRadius: 2 }} />
                  )}
                  <Title order={3} fz="lg">
                    {base.name} allies
                  </Title>
                </Group>
                <Group gap="xs" wrap="nowrap">
                  <Text size="sm" c="dimmed">
                    {rosterTotal(ally, own)} pts
                  </Text>
                  <Tooltip label={`Remove the ${base.name} allies`}>
                    <ActionIcon
                      variant="subtle"
                      color="red"
                      aria-label={`Remove the ${base.name} allies`}
                      onClick={() => setAllies(allies.filter((a) => a.key !== contingent.key))}
                    >
                      <IconTrash size={16} />
                    </ActionIcon>
                  </Tooltip>
                </Group>
              </Group>
              {base.periods?.length ? (
                <PeriodPicker
                  nation={base}
                  period={contingent.period}
                  labelId={`period-picker-label-${contingent.key}`}
                  onChange={(period) => update({ ...contingent, period })}
                />
              ) : null}
              <BrigadeBoard
                nation={ally}
                roster={own}
                ally
                onChange={(r) => update({ ...contingent, period: r.period, brigadeInstances: r.brigadeInstances })}
              />
            </Stack>
          </Paper>
        );
      })}

      <Select
        placeholder="Add allies from…"
        aria-label="Add an allied contingent"
        data={options}
        value={null}
        onChange={add}
        comboboxProps={{ withinPortal: true }}
        maw={320}
      />
    </Stack>
  );
}
