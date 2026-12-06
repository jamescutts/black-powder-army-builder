"use client";

import { SegmentedControl, Text } from "@mantine/core";
import type { Nation } from "@/data/types";
import { capital } from "@/data/rulesets";
import { periodWord } from "@/lib/periods";

const ANY = "any";

/**
 * The list's campaign period, for books that divide their lists into them (Albion Triumphant's Peninsular
 * Early, Middle and Late), at the top of the Army command card: it decides what the rest of the list can
 * take. "Any" keeps every period's choices on offer.
 */
export function PeriodPicker({
  nation,
  period,
  onChange,
  labelId = "period-picker-label",
}: {
  nation: Nation;
  period: string | undefined;
  onChange: (period: string | undefined) => void;
  /** Its label's id, for a page with more than one (an allied contingent's own) */
  labelId?: string;
}) {
  if (!nation.periods?.length) return null;
  const word = periodWord(nation);
  return (
    <div className="period-picker">
      <Text size="sm" fw={600} id={labelId}>
        {nation.periodWord ? capital(word) : "Campaign period"}
      </Text>
      <SegmentedControl
        fullWidth
        color="brown"
        aria-labelledby={labelId}
        // A list whose period is picked first shows none chosen until it is
        value={period ?? (nation.periodRequired ? nation.periods[0].id : nation.periodChosenFirst ? "" : ANY)}
        onChange={(value) => onChange(value === ANY ? undefined : value)}
        data={[
          // A list whose periods are each a list of their own (Glory Hallelujah!'s years) has no "Any"
          ...(nation.periodRequired || nation.periodChosenFirst
            ? []
            : [
                {
                  value: ANY,
                  label: (
                    <span className="period-option">
                      <span>Any</span>
                      <span className="period-years">every {word}</span>
                    </span>
                  ),
                },
              ]),
          ...nation.periods.map((p) => ({
            value: p.id,
            label: (
              <span className="period-option">
                <span>{p.label}</span>
                {p.years && <span className="period-years">{p.years}</span>}
              </span>
            ),
          })),
        ]}
      />
    </div>
  );
}
