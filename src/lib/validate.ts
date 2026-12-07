import type { Nation } from "@/data/types";
import { termsFor } from "@/data";
import { capital } from "@/data/rulesets";
import { getForce } from "@/data/battles";
import { rosterFromForce } from "@/lib/forces";
import type { RosterState, RosterUnitLine } from "@/types/army";
import { limitInPeriod, unitPeriodBlocked } from "@/lib/periods";
import { commanderLines, famousOf } from "@/lib/units";
import { fractionText, shareOf } from "@/lib/fractions";
import { brigadeTotal, ownTotal, rosterTotal } from "@/lib/points";
import { alliesOf, allyChoices, allyRuleFor } from "@/lib/allies";
import {
  resolveLine,
  attachRule,
  attachTargets,
  batteriesIn,
  brigadeUnitLines,
  freeLines,
  limitText,
  optionAllowance,
  optionTaken,
  optionTakenInArmy,
  unitNoun,
} from "@/lib/options";
import {
  countByType,
  effectiveMax,
  battalionCount,
  mixedOthers,
  requirementMet,
  requirementLabel,
  unitCapRequirementMet,
  effectiveUnitCapMax,
  brigadeCountRequirementMet,
  slotUnitCount,
  countUnitsInInstance,
  armyUnitCountRequirementMet,
  countCappedUnits,
  countUnitsInArmy,
  choicesTaken,
  regimentsHolding,
  commandRulesInForce,
  brigadesHoldingUnits,
} from "@/lib/brigadeLimits";

export interface ValidationIssue {
  /**
   * "error": something breaks the list's rules (too many, not allowed, can't be combined). "todo":
   * something the list still needs (a commander, a brigade's minimum), the normal state of a list
   * that's still being built, so it's shown calmly rather than as a mistake. "historical": a list started
   * from a historical force breaks the rules here just as that force did, so it's shown as the history
   * rather than a mistake (see `validateRoster`).
   */
  level: "error" | "todo" | "historical";
  /** A todo the slot's own badge already shows ("needs 1–2"), so the brigade card needn't repeat it */
  shownOnSlot?: boolean;
  message: string;
  /** The brigade instance this issue is about, when it's about one brigade rather than the whole army */
  brigadeKey?: string;
}

/**
 * What breaks the list's rules, and what it still needs. A list started from a historical force
 * (`sourceForceId`) has whatever that force itself breaks marked "historical" instead: the same issue,
 * about the same brigade, in the force as it was built. Change it so the issue reads differently (more
 * Light battalions than history had, say) and it's an ordinary issue again.
 */
/** What issues with the army's own commander start with: "Army Command" (Pike & Shotte's "Overall Command") */
function commandLabel(nation: Nation): string {
  return `${capital(termsFor(nation).armyCommander.split(" ")[0])} Command`;
}

export function validateRoster(nation: Nation, roster: RosterState): ValidationIssue[] {
  const issues = rulesIssues(nation, roster);
  const force = roster.sourceForceId ? getForce(roster.sourceForceId) : undefined;
  if (!force || force.nationId !== nation.id || issues.length === 0) return issues;
  // The force as built, with the list's own names and period, so renaming a brigade or choosing
  // another period doesn't change how its issues read
  const template = rosterFromForce(nation, force).roster;
  const names = new Map(roster.brigadeInstances.map((b) => [b.key, b.name]));
  template.armyName = roster.armyName;
  template.period = roster.period;
  template.brigadeInstances = template.brigadeInstances.map((b) => (names.has(b.key) ? { ...b, name: names.get(b.key) } : b));
  const id = (i: ValidationIssue) => `${i.brigadeKey ?? ""}\u0000${i.message}`;
  const historical = new Set(rulesIssues(nation, template).map(id));
  return issues.map((i) => (historical.has(id(i)) ? { ...i, level: "historical" as const } : i));
}

function rulesIssues(nation: Nation, roster: RosterState): ValidationIssue[] {
  const issues: ValidationIssue[] = [];

  // Determine which Command units are army-level (not tied to a brigade as its required commander)
  const brigadeCommanderIds = new Set(
    nation.brigades.map((b) => b.commanderUnitId).filter((id): id is string => Boolean(id))
  );
  const hasArmyCommandUnits = nation.units.some(
    (u) => u.category === "Command" && !brigadeCommanderIds.has(u.id)
  );

  const commandTotal = roster.commandItems.reduce((s, l) => s + l.qty, 0);
  if (hasArmyCommandUnits && commandTotal === 0 && !nation.armyCommandOptional && !roster.asAlly) {
    issues.push({
      level: "todo",
      message: `${commandLabel(nation)}: an ${termsFor(nation).armyCommander} is required`,
    });
  }
  // A famous general leads only once: a second Custer, or Edward IV both before and after Towton, is flagged
  // where he's picked again
  const seen = new Set<string>();
  for (const { line, brigadeKey } of commanderLines(roster)) {
    const who = famousOf(nation.units.find((u) => u.id === line.unitId), line.variantLabel);
    if (!who) continue;
    if (seen.has(who)) issues.push({ level: "error", brigadeKey, message: `${who} already leads elsewhere in the army` });
    seen.add(who);
  }
  // A choice only the general may be, or that he may not (Once & Future King's kings, and its heroes still to roll)
  if (nation.generalLeadsBrigade) {
    for (const bi of roster.brigadeInstances) {
      const line = bi.commanderLine;
      const unit = line && nation.units.find((u) => u.id === line.unitId);
      const variant = unit?.variants?.find((v) => v.label === line?.variantLabel);
      if (!variant?.role) continue;
      const general = bi.key === roster.generalBrigadeKey;
      const who = variant.name ?? variant.label;
      // An allied contingent's leader, in its first division, may be one (Fergus Mór leading the Scots allies)
      if (variant.role === "general" && !general) {
        const as = roster.asAlly ? "the allies' leader" : `the ${termsFor(nation).armyCommander}`;
        issues.push({ level: "error", brigadeKey: bi.key, message: `${who} can only lead as ${as}` });
      } else if (variant.role === "division" && general && !roster.asAlly) {
        issues.push({ level: "error", brigadeKey: bi.key, message: `"${who}" can't be the ${termsFor(nation).armyCommander}: pick another for him` });
      }
    }
  }
  // A list whose period (the Wars of the Roses' side) is picked before anything else
  if (nation.periodChosenFirst && !roster.asAlly && !nation.periods?.some((p) => p.id === roster.period)) {
    issues.push({ level: "todo", message: `${commandLabel(nation)}: choose a ${nation.periodWord ?? "period"}` });
  }
  // A general who leads a division of his own: which one, once there's a division to choose
  if (
    nation.generalLeadsBrigade &&
    !roster.asAlly &&
    (!nation.periodChosenFirst || roster.period) &&
    !roster.brigadeInstances.some((b) => b.key === roster.generalBrigadeKey)
  ) {
    issues.push({ level: "todo", message: `${commandLabel(nation)}: choose the ${termsFor(nation).armyCommander}` });
  }
  if (commandTotal > 1) {
    issues.push({
      level: "error",
      message: `${commandLabel(nation)}: only one ${termsFor(nation).armyCommander} allowed (have ${commandTotal})`,
    });
  }

  // ─── Choices from another campaign period than the list's (Peninsular Early, Middle, Late) ───
  issues.push(...periodIssues(nation, roster));

  // Army total points (used for per-points caps like Earthworks "1 per 500 points")
  const armyTotalPoints = rosterTotal(nation, roster);

  for (const bt of nation.brigades) {
    const count = countByType(roster.brigadeInstances, bt.id);
    // A list whose general's division comes with him asks for the general instead, until he's picked
    const generalFirst = nation.generalLeadsBrigade && roster.brigadeInstances.length === 0;
    if (count < bt.min && !generalFirst) {
      issues.push({
        level: "todo",
        message: `${bt.name}: needs at least ${bt.min} (have ${count})`,
      });
    }
    // Per-points minimum floor, e.g. "at least 1 Line Brigade per 500 points"
    if (bt.minPerPoints && armyTotalPoints > 0) {
      const requiredByPoints = Math.ceil(armyTotalPoints / bt.minPerPoints.perPoints);
      if (count < requiredByPoints) {
        issues.push({
          level: "todo",
          message: `${bt.name}: needs at least ${requiredByPoints} for a ${armyTotalPoints}-point army (1 per ${bt.minPerPoints.perPoints} points; have ${count})`,
        });
      }
    }
    const max = effectiveMax(bt, roster.brigadeInstances);
    if (count > max) {
      const cappedByNames = bt.maxRatio?.brigadeTypeIds.map(
        (id) => nation.brigades.find((b) => b.id === id)?.name ?? id
      );
      issues.push({
        level: "error",
        message: `${bt.name}: maximum ${max} allowed right now (have ${count})${
          cappedByNames ? ` — capped by ${cappedByNames.join("/")} taken` : ""
        }`,
      });
    }

    if (count > 0 && !requirementMet(bt, roster.brigadeInstances)) {
      const label = requirementLabel(bt, nation.brigades);
      issues.push({
        level: "error",
        message: `${bt.name}: ${label ?? "prerequisite brigade not met"} (have ${count})`,
      });
    }
  }

  // A minimum any of several brigade types meets (the Ottomans' Janissary or Nizâm-ı Cedîd Brigades)
  for (const group of nation.brigadeGroupMins ?? []) {
    const have = roster.brigadeInstances.filter((bi) => group.brigadeTypeIds.includes(bi.brigadeTypeId)).length;
    if (have < group.min) {
      issues.push({ level: "todo", message: `Army: needs at least ${group.min} ${group.label} (have ${have})` });
    }
  }

  // Rules that turn on the army commander's choice (the Ottoman Sultan)
  for (const rule of commandRulesInForce(nation, roster)) {
    for (const bi of roster.brigadeInstances) {
      const bt = nation.brigades.find((b) => b.id === bi.brigadeTypeId);
      if (!bt) continue;
      if (rule.brigadeTypeIds?.includes(bt.id)) {
        issues.push({ level: "error", brigadeKey: bi.key, message: `${bt.name}: ${rule.label}` });
      }
      for (const { slotIndex } of (rule.slots ?? []).filter((s) => s.brigadeTypeId === bt.id)) {
        const filled = (bi.regimentSlots?.[slotIndex]?.length ?? 0) > 0 || (bi.slotLines[slotIndex] ?? []).some((l) => l.qty > 0);
        if (filled) {
          issues.push({ level: "error", brigadeKey: bi.key, message: `${bt.name} → ${bt.slots[slotIndex]?.label}: ${rule.label}` });
        }
      }
      const req = rule.requires;
      if (req?.brigadeTypeId === bt.id) {
        const have = roster.brigadeInstances.filter((b) => req.brigadeTypeIds.includes(b.brigadeTypeId)).length;
        if (have < req.min) issues.push({ level: "error", brigadeKey: bi.key, message: `${bt.name}: ${rule.label} (have ${have})` });
      }
    }
    if (rule.brigadesHolding) {
      const have = brigadesHoldingUnits(roster.brigadeInstances, rule.brigadesHolding.unitIds).length;
      if (have > rule.brigadesHolding.max) issues.push({ level: "error", message: `Army: ${rule.label} (have ${have})` });
    }
  }

  for (const bt of nation.brigades) {
    const instances = roster.brigadeInstances.filter((bi) => bi.brigadeTypeId === bt.id);
    if (instances.length === 0) continue;

    if (bt.commanderUnitId) {
      const missing = instances.filter((bi) => !bi.commanderLine).length;
      if (missing > 0) {
        issues.push({
          level: "todo",
          message: `${bt.name}: ${missing} ${missing === 1 ? termsFor(nation).brigade : termsFor(nation).brigades} missing a commander`,
        });
      }
    }

    // ─── Per-instance: max total battalions across all slots ──────────────
    if (bt.maxBattalions) {
      const cap = bt.maxBattalions;
      const noun = cap.noun ?? "battalions";
      for (const bi of instances) {
        const count = battalionCount(bt, bi);
        if (count > cap.max) {
          issues.push({
            level: "error",
            brigadeKey: bi.key,
            message: `${bt.name}: maximum ${cap.max} ${noun} per brigade (have ${count})`,
          });
        } else if (cap.min !== undefined && count < cap.min) {
          issues.push({
            level: "todo",
            brigadeKey: bi.key,
            message: `${bt.name}: needs at least ${cap.min} ${cap.min === 1 ? noun.replace(/s$/, "") : noun} (has ${count})`,
          });
        }
      }
    }

    // ─── Per-instance: a brigade mostly of one class ───────────────────────
    if (bt.mixLimit) {
      for (const bi of instances) {
        const others = mixedOthers(bt, bi);
        if (others > bt.mixLimit.maxOthers) {
          const labels = bt.mixLimit.groups.map((g) => g.label).join(" or all ");
          issues.push({
            level: "error",
            brigadeKey: bi.key,
            message:
              bt.mixLimit.maxOthers === 0
                ? `${bt.name}: regiments should be all ${labels} (has ${others} of the other)`
                : `${bt.name}: regiments should be all ${labels}, with up to ${bt.mixLimit.maxOthers} of the other (has ${others})`,
          });
        }
      }
    }

    // ─── Per-instance: max combined regiments across regiment slots ───────
    if (bt.maxRegimentsTotal) {
      for (const bi of instances) {
        const regTotal = bt.maxRegimentsTotal.slotIndices.reduce(
          (sum, si) => sum + (bi.regimentSlots?.[si]?.length ?? 0), 0
        );
        if (regTotal > bt.maxRegimentsTotal.max) {
          issues.push({
            level: "error",
            brigadeKey: bi.key,
            message: `${bt.name}: maximum ${bt.maxRegimentsTotal.max} regiments per brigade (have ${regTotal})`,
          });
        }
        const regMin = bt.maxRegimentsTotal.min;
        if (regMin !== undefined && regTotal < regMin) {
          issues.push({
            level: "todo",
            brigadeKey: bi.key,
            message: `${bt.name}: needs at least ${regMin} regiment${regMin === 1 ? "" : "s"} per brigade (have ${regTotal})`,
          });
        }
      }
    }

    // ─── Army-wide: regiment slot armyMax (e.g. 1 Light Regiment per division) ─
    bt.slots.forEach((slot, si) => {
      if (!slot.regiment || slot.regiment.armyMax === undefined) return;
      const armyMax = slot.regiment.armyMax;
      // Count these regiments across all instances of THIS brigade type
      const armyRegCount = instances.reduce(
        (sum, bi) => sum + (bi.regimentSlots?.[si]?.length ?? 0), 0
      );
      if (armyRegCount > armyMax) {
        issues.push({
          level: "error",
          message: `${bt.name} → ${slot.regiment.label}: maximum ${armyMax} in the army (have ${armyRegCount})`,
        });
      }
    });

    bt.slots.forEach((slot, i) => {
      // ─── Regiment-based slot ───────────────────────────────────────────
      if (slot.regiment) {
        const regDef = slot.regiment;
        for (const bi of instances) {
          const regiments = bi.regimentSlots?.[i] ?? [];
          // Check regiment count
          if (regiments.length < regDef.min) {
            issues.push({
              level: "todo",
              shownOnSlot: true,
              brigadeKey: bi.key,
              message: `${bt.name} → ${slot.label}: needs at least ${regDef.min} ${regDef.label}${regDef.min > 1 ? "s" : ""} (have ${regiments.length})`,
            });
          }
          if (regiments.length > regDef.max) {
            issues.push({
              level: "error",
              brigadeKey: bi.key,
              message: `${bt.name} → ${slot.label}: maximum ${regDef.max} ${regDef.label}${regDef.max > 1 ? "s" : ""} allowed (have ${regiments.length})`,
            });
          }
          // Check each regiment's sub-slots
          regiments.forEach((reg, regIdx) => {
            regDef.slots.forEach((subSlot, subIdx) => {
              const lines = reg.slotLines[subIdx] ?? [];
              const total = lines.reduce((s, l) => s + l.qty, 0);
              if (total < subSlot.min) {
                issues.push({
                  level: "todo",
                  shownOnSlot: true,
                  brigadeKey: bi.key,
                  message: `${bt.name} → ${regDef.label} #${regIdx + 1} → ${subSlot.label}: needs at least ${subSlot.min} (have ${total})`,
                });
              }
              if (total > subSlot.max) {
                issues.push({
                  level: "error",
                  brigadeKey: bi.key,
                  message: `${bt.name} → ${regDef.label} #${regIdx + 1} → ${subSlot.label}: maximum ${subSlot.max} allowed (have ${total})`,
                });
              }
              // Single-unit-type constraint within the sub-slot (no mixing)
              if (subSlot.singleUnitType) {
                const distinct = new Set(lines.filter((l) => l.qty > 0).map((l) => l.unitId));
                if (distinct.size > 1) {
                  const names = [...distinct].map(
                    (id) => nation.units.find((u) => u.id === id)?.name ?? id
                  );
                  issues.push({
                    level: "error",
                    brigadeKey: bi.key,
                    message: `${bt.name} → ${regDef.label} #${regIdx + 1} → ${subSlot.label}: cannot mix types (have ${names.join(", ")})`,
                  });
                }
              }
              // Per-unit caps within the sub-slot
              for (const limit of subSlot.unitLimits ?? []) {
                const uTotal = lines.filter((l) => l.unitId === limit.unitId).reduce((s, l) => s + l.qty, 0);
                if (uTotal > limit.max) {
                  const uName = nation.units.find((u) => u.id === limit.unitId)?.name ?? limit.unitId;
                  issues.push({
                    level: "error",
                    brigadeKey: bi.key,
                    message: `${bt.name} → ${regDef.label} #${regIdx + 1} → ${subSlot.label}: maximum ${limit.max} ${uName} (have ${uTotal})`,
                  });
                }
              }
            });
          });
        }
        return; // skip flat-slot logic for this slot
      }

      // ─── Flat slot ─────────────────────────────────────────────────────
      const slotMax = slot.maxPerPoints
        ? Math.floor(armyTotalPoints / slot.maxPerPoints.perPoints)
        : slot.max;
      for (const bi of instances) {
        const lines = bi.slotLines[i] ?? [];
        const total = lines.reduce((s, l) => s + l.qty, 0);
        if (total < slot.min) {
          issues.push({
            level: "todo",
            shownOnSlot: true,
            brigadeKey: bi.key,
            message: `${bt.name} → ${slot.label}: needs at least ${slot.min} (have ${total})`,
          });
        }
        if (total > slotMax) {
          const reason = slot.maxPerPoints ? ` (1 per ${slot.maxPerPoints.perPoints} pts, army is ${armyTotalPoints} pts)` : "";
          issues.push({
            level: "error",
            brigadeKey: bi.key,
            message: `${bt.name} → ${slot.label}: maximum ${slotMax} allowed${reason} (have ${total})`,
          });
        }
        // Check single-unit-type constraint (e.g. cannot mix Cuirassier and Dragoon)
        if (slot.singleUnitType) {
          const distinctUnitIds = new Set(lines.filter((l) => l.qty > 0).map((l) => l.unitId));
          if (distinctUnitIds.size > 1) {
            const names = [...distinctUnitIds].map(
              (id) => nation.units.find((u) => u.id === id)?.name ?? id
            );
            issues.push({
              level: "error",
              brigadeKey: bi.key,
              message: `${bt.name} → ${slot.label}: cannot mix types (have ${names.join(", ")})`,
            });
          }
        }
        // Check mutually exclusive unit groups: at most `maxGroups` (default 1) may be present
        if (slot.mutuallyExclusiveGroups) {
          const maxGroups =
            slot.mutuallyExclusiveGroups.find((g) => g.maxGroups != null)?.maxGroups ?? 1;
          const presentGroups = slot.mutuallyExclusiveGroups.filter((g) =>
            lines.some((l) => l.qty > 0 && g.unitIds.includes(l.unitId))
          );
          if (presentGroups.length > maxGroups) {
            const labels = presentGroups.map((g, idx) =>
              g.label ?? g.unitIds.map((id) => nation.units.find((u) => u.id === id)?.name ?? id).join("/") ?? `group ${idx + 1}`
            );
            const choose =
              maxGroups === 1 ? "choose one option" : `choose at most ${maxGroups} options`;
            issues.push({
              level: "error",
              brigadeKey: bi.key,
              message: `${bt.name} → ${slot.label}: too many options selected (${labels.join(", ")}) — ${choose}`,
            });
          }
        }
        // Check per-brigade-instance unit limits (e.g. up to 2 Dragoon per this brigade)
        for (const limit of slot.unitLimits ?? []) {
          const unitTotal = lines
            .filter((l) => l.unitId === limit.unitId)
            .reduce((s, l) => s + l.qty, 0);
          if (limit.min !== undefined && unitTotal < limit.min) {
            const unitName = nation.units.find((u) => u.id === limit.unitId)?.name ?? limit.unitId;
            issues.push({
              level: "todo",
              shownOnSlot: true,
              brigadeKey: bi.key,
              message: `${bt.name} → ${slot.label}: needs at least ${limit.min} ${unitName} (have ${unitTotal})`,
            });
          }
          if (unitTotal > limit.max) {
            const unitName = nation.units.find((u) => u.id === limit.unitId)?.name ?? limit.unitId;
            issues.push({
              level: "error",
              brigadeKey: bi.key,
              message: `${bt.name} → ${slot.label}: maximum ${limit.max} ${unitName} per ${termsFor(nation).brigade} (have ${unitTotal})`,
            });
          }
        }
        // Check combined group limits (e.g. up to 1 Cossack OR Uhlan combined)
        for (const grp of slot.unitGroupLimits ?? []) {
          const grpTotal = lines
            .filter((l) => grp.unitIds.includes(l.unitId))
            .reduce((s, l) => s + l.qty, 0);
          if (grpTotal > grp.max) {
            const label = grp.label ??
              grp.unitIds.map((id) => nation.units.find((u) => u.id === id)?.name ?? id).join(" / ");
            issues.push({
              level: "error",
              brigadeKey: bi.key,
              message: `${bt.name} → ${slot.label}: maximum ${grp.max} ${label} combined per ${termsFor(nation).brigade} (have ${grpTotal})`,
            });
          }
        }
        // Check dynamic per-unit limits (regimental artillery ratios)
        for (const dyn of slot.dynamicUnitLimits ?? []) {
          const uTotal = lines.filter((l) => l.unitId === dyn.unitId).reduce((s, l) => s + l.qty, 0);
          if (uTotal === 0) continue;
          const uName = nation.units.find((u) => u.id === dyn.unitId)?.name ?? dyn.unitId;

          if (dyn.perBattalions) {
            const battalions = dyn.perBattalions.countSlotIndices.reduce(
              (sum, idx) => sum + slotUnitCount(bi, idx), 0
            );
            const allowed = Math.floor(battalions / dyn.perBattalions.ratio);
            if (uTotal > allowed) {
              issues.push({
                level: "error",
                brigadeKey: bi.key,
                message: `${bt.name} → ${slot.label}: maximum ${allowed} ${uName} (1 per ${dyn.perBattalions.ratio} battalions; ${battalions} in brigade, have ${uTotal})`,
              });
            }
          }

          if (dyn.perQualifyingRegiment) {
            const { regimentSlotIndices, minBattalions } = dyn.perQualifyingRegiment;
            let qualifying = 0;
            for (const idx of regimentSlotIndices) {
              const regs = bi.regimentSlots?.[idx] ?? [];
              for (const reg of regs) {
                const bnCount = reg.slotLines.reduce((s, ls) => s + ls.reduce((a, l) => a + l.qty, 0), 0);
                if (bnCount >= minBattalions) qualifying += 1;
              }
            }
            if (uTotal > qualifying) {
              issues.push({
                level: "error",
                brigadeKey: bi.key,
                message: `${bt.name} → ${slot.label}: maximum ${qualifying} ${uName} (1 per regiment${minBattalions > 1 ? ` of ${minBattalions}+ battalions` : ""}, have ${uTotal})`,
              });
            }
          }
        }
        // Check brigade-level unit count prerequisite (e.g. "artillery only if 6+ battalions in this brigade")
        if (total > 0 && !brigadeCountRequirementMet(slot, bi)) {
          const { min: needed, max: most } = slot.requiresBrigadeCount!;
          const have = countUnitsInInstance(bi, slot.requiresBrigadeCount!.unitIds);
          issues.push({
            level: "error",
            brigadeKey: bi.key,
            message:
              most !== undefined && have > most
                ? `${bt.name} → ${slot.label}: only with up to ${most} ${slot.requiresBrigadeCount!.noun ?? unitNoun(nation, slot.requiresBrigadeCount!.unitIds, most)} in this ${termsFor(nation).brigade} (have ${have})`
                : `${bt.name} → ${slot.label}: requires ${needed} qualifying units in this brigade first (have ${have})`,
          });
        }
        // Check army-wide unit count prerequisite (e.g. "requires 8+ infantry battalions in the army")
        if (total > 0 && !armyUnitCountRequirementMet(slot, roster.brigadeInstances)) {
          const needed = slot.requiresArmyUnitCount!.min;
          const have = countUnitsInArmy(roster.brigadeInstances, slot.requiresArmyUnitCount!.unitIds);
          issues.push({
            level: "error",
            brigadeKey: bi.key,
            message: `${bt.name} → ${slot.label}: requires ${needed} qualifying units in the army (have ${have})`,
          });
        }
      }

      for (const cap of slot.unitCaps ?? []) {
        const total = instances.reduce((sum, bi) => {
          const lines = bi.slotLines[i] ?? [];
          return sum + lines.filter((l) => l.unitId === cap.unitId).reduce((s, l) => s + l.qty, 0);
        }, 0);
        if (total === 0) continue;

        const unitName = nation.units.find((u) => u.id === cap.unitId)?.name ?? cap.unitId;

        // Check prerequisite brigade threshold
        if (!unitCapRequirementMet(cap, roster.brigadeInstances)) {
          const { brigadeTypeIds, min } = cap.requiresBrigades!;
          const names = brigadeTypeIds.map((id) => nation.brigades.find((b) => b.id === id)?.name ?? id).join(" or ");
          issues.push({
            level: "error",
            message: `${unitName}: needs ${min === 1 ? `a ${names}` : `${min} × ${names}`} in the army`,
          });
          continue;
        }

        // Check effective max (may be ratio-scaled)
        const max = effectiveUnitCapMax(cap, roster.brigadeInstances);
        if (total > max) {
          const reason = cap.maxRatio
            ? ` — scaled by brigades taken (1 per ${cap.maxRatio.ratio})`
            : "";
          issues.push({
            level: "error",
            message: `${unitName}: maximum ${max} in the army across all ${bt.name} brigades (have ${total})${reason}`,
          });
        }
      }
    });
  }

  // ─── Upgrades and downgrades: limits, and ones that can't be combined ──────
  const armyWideReported = new Set<string>();
  const armyMaxReported = new Set<string>();
  const sharedReported = new Set<string>();
  for (const bi of roster.brigadeInstances) {
    const bt = nation.brigades.find((b) => b.id === bi.brigadeTypeId);
    if (!bt?.options?.length) continue;

    for (const o of bt.options) {
      // An army-wide limit is reported once, for the army, not on every brigade
      if (o.limit?.armyWide) {
        if (armyWideReported.has(o.id)) continue;
        armyWideReported.add(o.id);
      }
      const taken = optionTaken(o, bi, roster.brigadeInstances);
      const allowed = optionAllowance(o, bi, roster.brigadeInstances);
      // Options sharing a limit (Highlanders, with or without Ferocious Charge) report it once
      const shared = [o.id, ...(o.limit?.sharedWith ?? [])].sort().join("+");
      const sharedKey = `${o.limit?.armyWide ? "army" : bi.key}:${shared}`;
      if (taken > allowed && !sharedReported.has(sharedKey)) {
        sharedReported.add(sharedKey);
        const noun =
          o.scope === "regiment" ? (taken === 1 ? "regiment" : "regiments") : unitNoun(nation, o.appliesTo, taken);
        const limit = o.scope === "regiment" ? null : limitText(nation, o);
        issues.push({
          level: "error",
          brigadeKey: o.limit?.armyWide ? undefined : bi.key,
          message: `${o.limit?.armyWide ? "Army" : bt.name}: ${o.label} on ${taken} ${noun}, only ${allowed} allowed${limit ? ` (${limit})` : ""}`,
        });
      }
      // A cap across the army on top of the brigade's own limit, reported once
      if (o.limit?.armyMax !== undefined && !armyMaxReported.has(o.id)) {
        armyMaxReported.add(o.id);
        const inArmy = optionTakenInArmy(o, roster.brigadeInstances);
        if (inArmy > o.limit.armyMax) {
          issues.push({
            level: "error",
            message: `Army: ${o.label} on ${inArmy} ${unitNoun(nation, o.appliesTo, inArmy)}, only ${o.limit.armyMax} allowed in the army`,
          });
        }
      }
    }

    for (const { line, regiment } of brigadeUnitLines(bi)) {
      const mine = (bt.options ?? []).filter((o) => line.options?.includes(o.id) || regiment?.options?.includes(o.id));
      const unitName = nation.units.find((u) => u.id === line.unitId)?.name ?? line.unitId;
      const clashes = new Set<string>();
      for (const a of mine) {
        for (const b of mine) {
          if (a === b) continue;
          const sameGroup = !!a.group && a.group === b.group && a.scope !== "regiment" && b.scope !== "regiment";
          if (sameGroup || a.excludes?.includes(b.id)) clashes.add([a.label, b.label].sort().join(" and "));
        }
      }
      for (const pair of clashes) {
        issues.push({
          level: "error",
          brigadeKey: bi.key,
          message: `${bt.name}: a ${unitName} can't be both ${pair}`,
        });
      }
    }
  }

  // ─── Batteries per brigade, counting army batteries attached to it ─────────
  const attach = attachRule(nation);
  if (attach) {
    for (const bi of attachTargets(nation, roster.brigadeInstances)) {
      const count = batteriesIn(nation, roster.brigadeInstances, bi.key);
      if (attach.maxPerBrigade !== undefined && count > attach.maxPerBrigade) {
        const bt = nation.brigades.find((b) => b.id === bi.brigadeTypeId);
        issues.push({
          level: "error",
          brigadeKey: bi.key,
          message: `${bt?.name ?? "Brigade"}: ${count} batteries, attached ones included; a brigade can have no more than ${attach.maxPerBrigade}`,
        });
      }
    }
  }

  // ─── Brigade types that can't be taken together (Prussia 1815: Cavalry or Landwehr Cavalry) ──
  // Either type may name the other, so a pair is found from both sides and reported once
  const taken = (id: string) => roster.brigadeInstances.some((bi) => bi.brigadeTypeId === id);
  for (const bt of nation.brigades) {
    if (!taken(bt.id)) continue;
    for (const other of nation.brigades) {
      const excluded = bt.excludesBrigadeTypes?.includes(other.id) || other.excludesBrigadeTypes?.includes(bt.id);
      if (excluded && bt.id < other.id && taken(other.id)) {
        issues.push({ level: "error", message: `${bt.name} and ${other.name} can't be taken together; choose one or the other` });
      }
    }
  }

  // ─── Regiment balance across the army (Austria: no more Hungarian than German) ──
  for (const rule of nation.regimentBalance ?? []) {
    const more = regimentsHolding(roster.brigadeInstances, rule.atMost);
    const fewer = regimentsHolding(roster.brigadeInstances, rule.atLeastAs);
    if (more > fewer) issues.push({ level: "error", message: `${rule.label} (have ${more} against ${fewer})` });
  }

  // ─── Per brigade: one kind can't outnumber another, choices, battery capacity, slot and regiment caps ──
  for (const bi of roster.brigadeInstances) {
    const bt = nation.brigades.find((b) => b.id === bi.brigadeTypeId);
    if (!bt) continue;
    if (bt.atLeastAsMany) {
      const have = countUnitsInInstance(bi, bt.atLeastAsMany.unitIds);
      const against = countUnitsInInstance(bi, bt.atLeastAsMany.asUnitIds);
      if (against * (bt.atLeastAsMany.ratio ?? 1) > have) {
        issues.push({ level: "error", brigadeKey: bi.key, message: `${bt.name}: ${bt.atLeastAsMany.label} (have ${have} against ${against})` });
      }
    }
    if (bt.minUnits) {
      const have = countUnitsInInstance(bi, bt.minUnits.unitIds);
      // Still to fill, as a slot's minimum is, not a mistake
      if (have < bt.minUnits.min) {
        issues.push({ level: "todo", brigadeKey: bi.key, message: `${bt.name}: needs ${bt.minUnits.label} (has ${have})` });
      }
    }
    if (bt.maxChoices) {
      const taken = choicesTaken(bt, bi);
      if (taken > bt.maxChoices.max) {
        issues.push({ level: "error", brigadeKey: bi.key, message: `${bt.name}: ${bt.maxChoices.label} (have ${taken})` });
      }
    }
    if (bt.maxBatteries !== undefined) {
      const count = batteriesIn(nation, roster.brigadeInstances, bi.key);
      if (count > bt.maxBatteries) {
        issues.push({ level: "error", brigadeKey: bi.key, message: `${bt.name}: ${count} batteries, attached ones included; it can have no more than ${bt.maxBatteries}` });
      }
    }
  }
  for (const bt of nation.brigades) {
    const instances = roster.brigadeInstances.filter((bi) => bi.brigadeTypeId === bt.id);
    if (instances.length === 0) continue;
    bt.slots.forEach((slot, i) => {
      for (const cap of slot.unitGroupCaps ?? []) {
        const have = instances.reduce((s, bi) => s + (bi.slotLines[i] ?? []).filter((l) => cap.unitIds.includes(l.unitId)).reduce((t, l) => t + l.qty, 0), 0);
        if (have > cap.armyMax) issues.push({ level: "error", message: `${bt.name}: maximum ${cap.armyMax} ${cap.label} in the army (have ${have})` });
      }
      const above = slot.regiment?.limitBrigadesAbove;
      if (above) {
        const brigades = instances.filter((bi) => (bi.regimentSlots?.[i]?.length ?? 0) > above.count).length;
        if (brigades > above.maxBrigades) {
          issues.push({
            level: "error",
            message: `${bt.name}: only ${above.maxBrigades} brigade${above.maxBrigades === 1 ? "" : "s"} may take more than ${above.count} ${slot.regiment!.label}${above.count === 1 ? "" : "s"} (have ${brigades})`,
          });
        }
      }
    });
  }

  // ─── Brigade commanders' Staff Ratings (e.g. half of Russia's must be 7) ──
  const ratingRule = nation.brigadeCommanderRating;
  if (ratingRule) {
    // The brigades' commanders, and the army's own where the rule is on every commander (the Ottomans')
    const lines = [
      ...(ratingRule.includeArmyCommander ? roster.commandItems : []),
      ...roster.brigadeInstances.map((bi) => bi.commanderLine),
    ];
    const ratings = lines.flatMap((line) => {
      const unit = line && nation.units.find((u) => u.id === line.unitId);
      const rating = unit?.staffRating ?? unit?.variants?.find((v) => v.label === line?.variantLabel)?.staffRating;
      return rating === undefined ? [] : [rating];
    });
    const above = ratings.filter((r) => r > ratingRule.maxRating).length;
    const allowed = Math.floor(ratings.length * ratingRule.maxShareAbove);
    if (above > allowed) {
      const who = ratingRule.includeArmyCommander ? "commanders" : "brigade commanders";
      issues.push({
        level: "error",
        message: `${ratingRule.label}: ${above} of ${ratings.length} ${who} are rated above ${ratingRule.maxRating}, only ${allowed} may be`,
      });
    }
  }

  // ─── Army-wide points-percentage caps (e.g. Imperial Guard ≤ 25% of army) ──
  for (const cap of nation.pointsCaps ?? []) {
    if (armyTotalPoints === 0) continue;

    const cappedTotal = roster.brigadeInstances
      .filter((bi) => cap.brigadeTypeIds.includes(bi.brigadeTypeId))
      .reduce((sum, bi) => sum + brigadeTotal(nation, bi, freeLines(nation, roster)), 0);
    if (cappedTotal === 0) continue;

    const percent = (cappedTotal / armyTotalPoints) * 100;
    if (percent > cap.maxPercent) {
      const label = cap.label ?? "these brigades";
      issues.push({
        level: "error",
        message: `${label}: may not exceed ${cap.maxPercent}% of the army (currently ${Math.round(percent)}%, ${cappedTotal} of ${armyTotalPoints} pts)`,
      });
    }
  }

  // ─── Army-wide unit ratio caps (e.g. 1 Light battery per 6 battalions) ─────
  // ─── Units limited across the army, whichever brigade types they're in ───
  // Units only the general's own division may hold (Once & Future King's bodyguards, Gesith and Teulu)
  const ownOnly = nation.generalDivisionOnly;
  if (nation.generalLeadsBrigade && ownOnly && roster.generalBrigadeKey) {
    for (const bi of roster.brigadeInstances) {
      if (bi.key === roster.generalBrigadeKey) continue;
      const have = countUnitsInArmy([bi], ownOnly.unitIds);
      if (have > 0) {
        issues.push({
          level: "error",
          brigadeKey: bi.key,
          message: `${ownOnly.label} may only be in the ${roster.asAlly ? "allies' leading" : "general's"} ${termsFor(nation).brigade} (have ${have})`,
        });
      }
    }
  }

  for (const cap of nation.armyUnitCaps ?? []) {
    if (!limitInPeriod(cap.periods, roster.period)) continue;
    const have = countUnitsInArmy(roster.brigadeInstances, cap.unitIds);
    if (cap.max !== undefined && have > cap.max) {
      issues.push({ level: "error", message: `Army: up to ${cap.max} ${cap.label} (have ${have})` });
    }
    if (cap.min !== undefined && have < cap.min) {
      issues.push({ level: "todo", message: `Army: needs at least ${cap.min} ${cap.label} (have ${have})` });
    }
    if (cap.minShare) {
      const of = countUnitsInArmy(roster.brigadeInstances, cap.minShare.of);
      const needed = Math.ceil(of * cap.minShare.fraction - 1e-9);
      if (have < needed) {
        issues.push({
          level: "todo",
          message: `Army: at least ${fractionText(cap.minShare.fraction)} of the ${cap.minShare.ofLabel ?? unitNoun(nation, cap.minShare.of, 2)} must be ${cap.label} (have ${have} of ${of}, needs ${needed})`,
        });
      }
    }
    if (cap.share && have > 0) {
      const of = countUnitsInArmy(roster.brigadeInstances, cap.share.of);
      const allowed = shareOf(of, cap.share.fraction);
      if (have > allowed) {
        issues.push({
          level: "error",
          message: `Army: up to ${fractionText(cap.share.fraction)} of the ${cap.share.ofLabel ?? unitNoun(nation, cap.share.of, 2)} may be ${cap.label} (have ${have} of ${of}, ${allowed} allowed)`,
        });
      }
    }
  }

  // ─── How many generals may (or must) have each Staff Rating (Glory Hallelujah!) ───
  const ratingLimits = (nation.commanderRatingLimits ?? []).filter((l) => limitInPeriod(l.periods, roster.period));
  if (ratingLimits.length) {
    // Famous generals are their own choice, outside these limits, unless the limit is on every commander
    const ratingOf = (line: RosterUnitLine | null | undefined, includeFamous?: boolean) => {
      const unit = line && nation.units.find((u) => u.id === line.unitId);
      const variant = unit?.variants?.find((v) => v.label === line?.variantLabel);
      return variant?.famous && !includeFamous ? undefined : (unit?.staffRating ?? variant?.staffRating);
    };
    const lines = [...roster.commandItems, ...roster.brigadeInstances.map((bi) => bi.commanderLine)];
    for (const limit of ratingLimits) {
      // Only the commanders it names, where it names them
      const have = lines.filter(
        (line) =>
          line &&
          (!limit.unitIds || limit.unitIds.includes(line.unitId)) &&
          ratingOf(line, limit.includeFamous) === limit.rating
      ).length;
      const who = limit.label ?? "Generals";
      if (limit.max !== undefined && have > limit.max) {
        issues.push({ level: "error", message: `${who}: up to ${limit.max} of ${termsFor(nation).rating} ${limit.rating} (have ${have})` });
      }
      if (limit.min !== undefined && have < limit.min) {
        issues.push({ level: "todo", message: `${who}: needs at least ${limit.min} of ${termsFor(nation).rating} ${limit.rating} (have ${have})` });
      }
    }
  }

  // Only so many brigades may hold units with a rule (the Wars of the Roses' mercenaries, in half the divisions)
  for (const cap of nation.brigadeSpecialCaps ?? []) {
    const holding = roster.brigadeInstances.filter((bi) => {
      const bt = nation.brigades.find((b) => b.id === bi.brigadeTypeId);
      const lines: { line: RosterUnitLine; regimentOptions?: string[] }[] = [
        ...bi.slotLines.flat().map((line) => ({ line })),
        ...(bi.regimentSlots ?? []).flatMap((regs) =>
          (regs ?? []).flatMap((reg) => reg.slotLines.flat().map((line) => ({ line, regimentOptions: reg.options })))
        ),
      ];
      return lines.some(({ line, regimentOptions }) =>
        resolveLine(nation, line, { bt, regimentOptions })?.special.some((s) => s === cap.special || s.startsWith(`${cap.special}:`))
      );
    });
    const allowed = Math.ceil(roster.brigadeInstances.length * cap.maxShare);
    if (holding.length > allowed) {
      const t = termsFor(nation);
      issues.push({
        level: "error",
        message: `Army: ${cap.label} in at most ${allowed} of the ${roster.brigadeInstances.length} ${t.brigades} (${Math.round(cap.maxShare * 100)}%, rounding up; ${holding.length} have them)`,
      });
    }
  }

  for (const cap of nation.unitRatioCaps ?? []) {
    const capCount = countCappedUnits(
      roster.brigadeInstances.filter((bi) => !cap.brigadeTypeIds || cap.brigadeTypeIds.includes(bi.brigadeTypeId)),
      cap.capUnitIds,
      cap.halfOptionIds
    );
    if (capCount === 0) continue;
    const perCount = countUnitsInArmy(roster.brigadeInstances, cap.perUnitIds);
    const allowed = Math.floor(perCount / cap.ratio) * (cap.each ?? 1);
    if (capCount > allowed) {
      const label = cap.label ?? "these units";
      issues.push({
        level: "error",
        message: cap.perLabel
          ? `Army: up to ${cap.each ?? 1} ${label} per ${cap.perLabel} (have ${capCount}, ${allowed} allowed)`
          : `${label}: maximum ${allowed} allowed (1 per ${cap.ratio}; have ${capCount}, based on ${perCount} qualifying units)`,
      });
    }
  }

  // ─── Allied contingents: each against its own list, and all within the army's allowance ───
  if (!roster.asAlly) issues.push(...allyIssues(nation, roster));

  return issues;
}

/**
 * What an army's allied contingents break: each is checked against its own list (its issues named for the
 * contingent, as its own cards in the builder show them), and together they're held to the main list's
 * `alliesRules`, as a share of the army's points or, in Hail Caesar's books, of its divisions
 */
function allyIssues(nation: Nation, roster: RosterState): ValidationIssue[] {
  const issues: ValidationIssue[] = [];
  const allies = alliesOf(roster);
  if (allies.length === 0) return issues;
  const t = termsFor(nation);
  const allowedIds = new Set(allyChoices(nation).map((n) => n.id));

  for (const ally of allies) {
    const label = `${ally.nation.name} allies`;
    if (!allowedIds.has(ally.nation.id)) {
      issues.push({ level: "error", message: `${label}: the ${nation.name} can't take them as allies` });
    }
    if (ally.roster.brigadeInstances.length === 0) {
      issues.push({ level: "todo", message: `${label}: add a ${termsFor(ally.nation).brigade}` });
    }
    for (const issue of validateRoster(ally.nation, ally.roster)) {
      const bi = issue.brigadeKey && ally.roster.brigadeInstances.find((b) => b.key === issue.brigadeKey);
      const type = bi ? (ally.nation.brigades.find((b) => b.id === bi.brigadeTypeId)?.name ?? "") : "";
      const text = bi
        ? `${brigadeDisplayName(ally.nation, ally.roster, bi.key)}: ${brigadeIssueText(issue.message, type)}`
        : issue.message;
      issues.push({ level: issue.level, message: `${label} · ${text}` });
    }
  }

  // The allowance, rule by rule: each contingent counts under the rule it joins by
  const total = rosterTotal(nation, roster);
  const brigades = roster.brigadeInstances.length + allies.reduce((n, a) => n + a.roster.brigadeInstances.length, 0);
  for (const rule of nation.alliesRules ?? []) {
    const under = allies.filter((a) => allyRuleFor(nation, a.nation.id) === rule);
    if (under.length === 0) continue;
    const names = [...new Set(under.map((a) => a.nation.name))].join(" and ");
    const share = rule.maxPercent === 50 ? "half" : `${rule.maxPercent}%`;
    if (rule.byDivisions) {
      const allied = under.reduce((n, a) => n + a.roster.brigadeInstances.length, 0);
      const allowed = Math.floor((brigades * rule.maxPercent) / 100);
      if (allied > allowed) {
        issues.push({
          level: "error",
          message: `Allies: up to ${share} the army's ${t.brigades} may be allied (${names}: ${allied} of ${brigades}, ${allowed} allowed)`,
        });
      }
    } else {
      const points = under.reduce((n, a) => n + ownTotal(a.nation, a.roster), 0);
      const allowed = Math.floor((total * rule.maxPercent) / 100);
      if (points > allowed) {
        issues.push({
          level: "error",
          message: `Allies: up to ${share} of the army's points (${names}: ${points} of ${total} pts, ${allowed} allowed)`,
        });
      }
    }
    // A rule open to "any one allied list" takes allies from one list only
    if (!rule.nationIds?.length && /\b(one|single)\b/.test(rule.note ?? "")) {
      const lists = new Set(under.map((a) => a.nation.id));
      if (lists.size > 1) {
        issues.push({ level: "error", message: `Allies: from one allied list only (have ${names})` });
      }
    }
  }
  return issues;
}

/** "2nd Infantry Brigade" when the army has more than one of that type, otherwise just "Infantry Brigade" */
export function brigadeDisplayName(nation: Nation, roster: RosterState, brigadeKey: string): string {
  const bi = roster.brigadeInstances.find((b) => b.key === brigadeKey);
  const name = nation.brigades.find((b) => b.id === bi?.brigadeTypeId)?.name ?? capital(termsFor(nation).brigade);
  if (!bi) return name;
  // A brigade the player has named goes by that name, with its type after it
  if (bi.name?.trim()) return `${bi.name.trim()} (${name})`;
  const sameType = roster.brigadeInstances.filter((b) => b.brigadeTypeId === bi.brigadeTypeId);
  if (sameType.length < 2) return name;
  const n = sameType.indexOf(bi) + 1;
  const suffix = n % 10 === 1 && n % 100 !== 11 ? "st" : n % 10 === 2 && n % 100 !== 12 ? "nd" : n % 10 === 3 && n % 100 !== 13 ? "rd" : "th";
  return `${n}${suffix} ${name}`;
}

/** "attached to 2nd Infantry Brigade", for a battery attached to a brigade still in the army */
export function attachedText(nation: Nation, roster: RosterState, attachedTo: string | undefined): string | null {
  if (!attachedTo || !roster.brigadeInstances.some((b) => b.key === attachedTo)) return null;
  return `attached to ${brigadeDisplayName(nation, roster, attachedTo)}`;
}

/** An issue's message without the brigade name in front, for showing on that brigade's own card */
export function brigadeIssueText(message: string, brigadeName: string): string {
  const text = message.startsWith(`${brigadeName}: `)
    ? message.slice(brigadeName.length + 2)
    : message.startsWith(`${brigadeName} → `)
      ? message.slice(brigadeName.length + 3)
      : message;
  return text.charAt(0).toUpperCase() + text.slice(1);
}

/** Asks the builder to open a brigade's card and scroll to it, e.g. from the roster's issue list */
export const REVEAL_BRIGADE_EVENT = "army-builder:reveal-brigade";

/** A brigade's own name if the player has given it one, otherwise its type, e.g. "Infantry Brigade" */
export function brigadeLabel(bi: { name?: string }, typeName: string): string {
  return bi.name?.trim() || typeName;
}

/**
 * What a list has from outside its campaign period, once one is chosen: a brigade, a slot's units, a unit
 * in a slot, an upgrade or a commander's Staff Rating from another period. Uses the period view of the
 * nation (`nationForPeriod`), which marks them.
 */
function periodIssues(nation: Nation, roster: RosterState): ValidationIssue[] {
  const period = nation.periods?.find((p) => p.id === roster.period);
  if (!period) return [];
  const notIn = nation.periodWord ? `not for the ${period.label} ${nation.periodWord}` : `not in the ${period.label} period`;
  const issues: ValidationIssue[] = [];
  const variantIssue = (line: RosterUnitLine | null | undefined, where: string, brigadeKey?: string) => {
    if (!line) return;
    const variant = nation.units.find((u) => u.id === line.unitId)?.variants?.find((v) => v.label === line.variantLabel);
    if (variant?.periodBlocked) {
      issues.push({ level: "error", brigadeKey, message: `${where}: ${variant.label}, ${notIn}` });
    }
  };
  roster.commandItems.forEach((line) => variantIssue(line, commandLabel(nation)));

  for (const bi of roster.brigadeInstances) {
    const bt = nation.brigades.find((b) => b.id === bi.brigadeTypeId);
    if (!bt) continue;
    if (bt.periodBlocked) {
      issues.push({ level: "error", brigadeKey: bi.key, message: `${bt.name}: ${notIn} (${bt.periodBlocked})` });
    }
    variantIssue(bi.commanderLine, bt.name, bi.key);
    bt.slots.forEach((slot, i) => {
      const lines = bi.slotLines[i] ?? [];
      if (slot.periodBlocked && lines.length) {
        issues.push({ level: "error", brigadeKey: bi.key, message: `${bt.name} → ${slot.label}: ${notIn} (${slot.periodBlocked})` });
        return;
      }
      for (const unitId of new Set(lines.map((l) => l.unitId))) {
        const why = unitPeriodBlocked(nation, slot, unitId, roster.period);
        const name = nation.units.find((u) => u.id === unitId)?.name ?? unitId;
        if (why) issues.push({ level: "error", brigadeKey: bi.key, message: `${bt.name}: ${name}, ${notIn} (${why})` });
      }
    });
    const taken = new Set(
      brigadeUnitLines(bi).flatMap(({ line, regiment }) => [...(line.options ?? []), ...(regiment?.options ?? [])])
    );
    for (const o of bt.options ?? []) {
      if (o.periodBlocked && taken.has(o.id)) {
        issues.push({ level: "error", brigadeKey: bi.key, message: `${bt.name}: ${o.label}, ${notIn}` });
      }
    }
  }
  return issues;
}
