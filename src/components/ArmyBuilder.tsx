"use client";

import { useEffect, useMemo, useRef, useState } from "react";
import { useRouter, useSearchParams } from "next/navigation";
import Link from "next/link";
import {
  Anchor,
  Breadcrumbs,
  Button,
  Container,
  Grid,
  Group,
  Menu,
  Select,
  Stack,
  Text,
  Title,
} from "@mantine/core";
import {
  IconBook2,
  IconChevronDown,
  IconChevronLeft,
  IconCopy,
  IconEraser,
  IconFolder,
  IconPlus,
  IconTrash,
} from "@tabler/icons-react";
import { supplements, getSupplement, getNation, getNationsForSupplement, nationGroups, nationHref, rulesetIdOf, supplementHref, termsFor } from "@/data";
import { getRuleset, RULES_PATH } from "@/data/rulesets";
import { CommunityBadge } from "./CommunityBadge";
import type { RosterState } from "@/types/army";
import type { Nation } from "@/data/types";
import { emptyRoster } from "@/types/army";
import { startingRoster } from "@/lib/newRoster";
import { battleHref, campaignHref, forceHref, HISTORICAL_FORCES_PATH, rosterFromForce } from "@/lib/forces";
import { battleOf, forcesFor, getCampaign, getForce } from "@/data/battles";
import { ForceOrigin } from "@/components/ForceOrigin";
import { nationForPeriod, rosterFlag } from "@/lib/periods";
import { BrigadeBoard } from "@/components/BrigadeBoard";
import { RosterBar, RosterPanel } from "@/components/RosterPanel";
import { ForceOrgNotes } from "@/components/ForceOrgNotes";
import { AlliedContingents } from "@/components/AlliedContingents";
import {
  deleteList,
  duplicateList,
  listHref,
  listSaved,
  listSavedFor,
  loadList,
  newListId,
  saveList,
  type SavedList,
} from "@/lib/storage";
import { rosterTotal } from "@/lib/points";
import { ConfirmModal } from "@/components/ConfirmModal";
import { AntaresBoard, AntaresRosterPanel } from "@/components/AntaresBoard";

function FlagIcon({ src, alt }: { src: string; alt: string }) {
  return (
    <div
      style={{
        position: "relative",
        width: 20,
        height: 14,
        borderRadius: 2,
        overflow: "hidden",
        flexShrink: 0,
      }}
    >
      <img
        src={src}
        alt={alt}
        style={{ width: "100%", height: "100%", objectFit: "cover", display: "block" }}
      />
      <div
        style={{
          position: "absolute",
          inset: 0,
          background: [
            "radial-gradient(ellipse at center, transparent 40%, rgba(60,30,5,0.35) 100%)",
            "linear-gradient(135deg, rgba(180,130,60,0.18) 0%, rgba(120,70,20,0.22) 100%)",
          ].join(", "),
          mixBlendMode: "multiply",
          pointerEvents: "none",
        }}
      />
    </div>
  );
}

/**
 * The army builder for one army list: the list the address names (?list=...), else this army's most recent
 * list, else a new one. Given a historical force (its page under Historical forces), it opens that force as a
 * new list instead, unsaved until it's changed, when it moves to an address of its own like any list.
 */
export function ArmyBuilder({ nationId, forceId }: { nationId: string; forceId?: string }) {
  const router = useRouter();

  const nation = useMemo(() => getNation(nationId)!, [nationId]);

  const searchParams = useSearchParams();
  const listParam = forceId ? null : searchParams.get("list");
  // A historical force to start a new list from, on its page under Historical forces
  const forceParam = forceId ?? null;

  const [roster, setRoster] = useState<RosterState>(() => emptyRoster(nationId));
  // Which saved list is open. Until one has been read back from the browser, nothing is saved, so the
  // empty starting army can't overwrite the real one.
  const [listId, setListId] = useState<string | null>(null);
  // The starting army of a new list, until it's first changed: it isn't saved until then
  const untouched = useRef<string | null>(null);

  // The list is driven by the address: the one it names, else this nation's most recently changed list,
  // else a new one. Read after mount, as localStorage isn't available while rendering on the server.
  useEffect(() => {
    // A historical force opens as a new list, but like any new list it isn't saved (and so isn't in My
    // armies) until it's changed; the address keeps naming the force until then
    const force = forceParam ? getForce(forceParam) : undefined;
    if (force && force.nationId === nation.id) {
      const start = rosterFromForce(nationForPeriod(nation, force.period), force).roster;
      untouched.current = JSON.stringify(start);
      setRoster(start);
      setListId(newListId());
      return;
    }
    let id = listParam;
    if (!id) {
      id = listSavedFor(nation.id)[0]?.id ?? newListId();
      router.replace(listHref(nation.supplementId, nation.id, id), { scroll: false });
    } else {
      // A list from another nation (an edited or old link) opens on its own nation's page
      const elsewhere = listSaved().find((l) => l.id === id && l.roster.nationId !== nation.id);
      const other = elsewhere && getNation(elsewhere.roster.nationId);
      if (other) {
        router.replace(listHref(other.supplementId, other.id, id));
        return;
      }
    }
    const saved = loadList(nation, id);
    // A new list starts with the brigades the army must have. Until it's changed it isn't saved, so
    // opening a nation and leaving doesn't leave a list behind.
    const start = saved ?? startingRoster(nation);
    untouched.current = saved ? null : JSON.stringify(start);
    setRoster(start);
    setListId(id);
  }, [nation, listParam, forceParam, router]);

  useEffect(() => {
    if (!listId || roster.nationId !== nationId) return;
    if (untouched.current !== null) {
      if (JSON.stringify(roster) === untouched.current) return;
      untouched.current = null;
      // A historical force, first changed: it's a list of its own now, so the address names it
      if (forceParam) {
        saveList(listId, roster);
        router.replace(listHref(nation.supplementId, nation.id, listId), { scroll: false });
        return;
      }
    }
    saveList(listId, roster);
  }, [roster, listId, nationId, forceParam, nation, router]);

  // The roster card follows you down the page, shown in full. While it fits the window it sticks 16px
  // from the top; once it's taller, it sticks by its foot instead (a negative top), so it scrolls with the
  // page until its status and buttons reach the bottom of the window, and stays there.
  const stickyRef = useRef<HTMLDivElement>(null);
  const [stickyTop, setStickyTop] = useState(16);
  useEffect(() => {
    const el = stickyRef.current;
    if (!el) return;
    const fit = () => setStickyTop(Math.min(16, window.innerHeight - el.offsetHeight - 16));
    // Called once on observing, then whenever the card grows or shrinks
    const observer = new ResizeObserver(fit);
    observer.observe(el);
    window.addEventListener("resize", fit);
    return () => {
      observer.disconnect();
      window.removeEventListener("resize", fit);
    };
  }, [listId]);

  // The list as it stands in its campaign period (Peninsular Early, Middle or Late): that period's limits,
  // and what belongs to another period marked so the builder greys it out and the checks flag it
  const periodNation = useMemo(() => nationForPeriod(nation, roster.period), [nation, roster.period]);
  const supplement = useMemo(
    () => getSupplement(nation.supplementId) ?? supplements[0],
    [nation.supplementId]
  );
  // The rule set it's built for, in the breadcrumbs
  const ruleset = getRuleset(rulesetIdOf(supplement));
  // What it calls brigades and ratings (Pike & Shotte's battalia and Command Rating)
  const terms = termsFor(nation);
  // The book's army lists, under its headings where it has them
  const nationOptionsForSupplement = useMemo(() => {
    const option = (n: Nation) => ({ value: n.id, label: n.name, flagFile: n.flagFile ?? n.flagFiles?.[0] });
    const groups = nationGroups(getNationsForSupplement(supplement.id));
    return groups.length === 1 && !groups[0].group
      ? groups[0].nations.map(option)
      : groups.map((g) => ({ group: g.group ?? "", items: g.nations.map(option) }));
  }, [supplement.id]);

  // The historical force the list was started from, and this army's forces to start another from
  const sourceForce = roster.sourceForceId ? getForce(roster.sourceForceId) : undefined;
  const sourceBattle = sourceForce && battleOf(sourceForce.id);
  const nationForces = useMemo(() => forcesFor(nation.id), [nation.id]);
  // On a historical force's own page, the way back is through its battle and campaign
  const forceTrail = useMemo(() => {
    const force = forceId ? getForce(forceId) : undefined;
    const battle = force && battleOf(force.id);
    if (!force || !battle) return null;
    return { force: force.name, battle, campaign: getCampaign(battle.campaign)?.name ?? "" };
  }, [forceId]);

  // Clearing or deleting throws the army away, so both ask first. Switching nation doesn't need asking:
  // the list is saved, and is in the Lists menu and My armies.
  const hasUnits = roster.commandItems.length > 0 || roster.brigadeInstances.length > 0 || !!roster.antares?.units.length;
  const isSaved = hasUnits || !!roster.armyName.trim();
  const [confirming, setConfirming] = useState<"clear" | "delete" | "reset" | null>(null);
  // This nation's other saved lists, for the Lists menu; read when it opens
  const [otherLists, setOtherLists] = useState<SavedList[]>([]);

  function handleNationChange(value: string | null) {
    if (!value) return;
    router.replace(nationHref({ id: value, supplementId: supplement.id }), { scroll: false });
  }

  const openList = (id: string) => router.push(listHref(supplement.id, nationId, id), { scroll: false });

  // Clearing starts the list again as a new one would (with its required brigades), keeping its name
  function handleClear() {
    setRoster({ ...startingRoster(nation), armyName: roster.armyName, period: roster.period });
    setConfirming(null);
  }

  // Resetting puts the force back as it fought, keeping the list's name
  function handleReset() {
    if (sourceForce) {
      const historical = rosterFromForce(nationForPeriod(nation, sourceForce.period), sourceForce).roster;
      setRoster({ ...historical, armyName: roster.armyName });
    }
    setConfirming(null);
  }

  // Deleting removes the list and opens this nation's next most recent one (or a new one)
  function handleDelete() {
    if (listId) deleteList(listId);
    setConfirming(null);
    setListId(null);
    const next = listSavedFor(nationId)[0]?.id ?? newListId();
    router.replace(listHref(supplement.id, nationId, next), { scroll: false });
  }

  function handleDuplicate() {
    if (!listId) return;
    saveList(listId, roster);
    const copy = duplicateList(listId);
    if (copy) openList(copy);
  }

  return (
    <>
      <ConfirmModal
        opened={confirming === "clear"}
        title="Clear this army?"
        confirmLabel="Clear army"
        onConfirm={handleClear}
        onCancel={() => setConfirming(null)}
      >
        This removes every unit and {terms.brigade} from {roster.armyName.trim() || "this army"}, keeping its name, and
        starts it again as a new list does, with any {terms.brigades} the army must have. It can&apos;t be undone.
      </ConfirmModal>
      <ConfirmModal
        opened={confirming === "reset"}
        title="Reset to historical?"
        confirmLabel="Reset"
        onConfirm={handleReset}
        onCancel={() => setConfirming(null)}
      >
        This puts {roster.armyName.trim() || "this army"} back as {sourceForce?.name ?? "the force"} fought at{" "}
        {sourceBattle?.name ?? "the battle"}, undoing every change you&apos;ve made to it. It can&apos;t be undone.
      </ConfirmModal>
      <ConfirmModal
        opened={confirming === "delete"}
        title="Delete this list?"
        confirmLabel="Delete list"
        onConfirm={handleDelete}
        onCancel={() => setConfirming(null)}
      >
        This deletes {roster.armyName.trim() || "this army"} from this browser. It can&apos;t be undone.
      </ConfirmModal>
      {/* Fleet-style page head: breadcrumbs, then the army's flag and name as the page title, with only its
          own description under it. Supplement and rule set are in the breadcrumbs, which link back. The
          installed app has a back link to the book instead, and no description. */}
      <Container size="xl" pt="lg" pb="sm" className="army-head">
        <Stack gap="sm">
          <Anchor
            component={Link}
            href={forceTrail ? battleHref(forceTrail.battle) : supplementHref(supplement)}
            size="sm"
            c="brown.7"
            className="army-back app-only"
          >
            <IconChevronLeft size={18} aria-hidden />
            {forceTrail ? forceTrail.battle.name : supplement.name}
          </Anchor>
          {forceTrail ? (
            <Breadcrumbs separator="›" className="army-crumbs app-hidden">
              <Anchor component={Link} href={HISTORICAL_FORCES_PATH} size="sm" c="brown.7">
                Historical forces
              </Anchor>
              <Anchor component={Link} href={campaignHref(forceTrail.battle.campaign)} size="sm" c="brown.7">
                {forceTrail.campaign}
              </Anchor>
              <Anchor component={Link} href={battleHref(forceTrail.battle)} size="sm" c="brown.7">
                {forceTrail.battle.name}
              </Anchor>
              <Text size="sm" c="dimmed">
                {forceTrail.force}
              </Text>
            </Breadcrumbs>
          ) : (
            <Breadcrumbs separator="›" className="army-crumbs app-hidden">
              <Anchor component={Link} href={RULES_PATH} size="sm" c="brown.7">
                Rules
              </Anchor>
              <Anchor component={Link} href={ruleset.href} size="sm" c="brown.7">
                {ruleset.name}
              </Anchor>
              <Anchor component={Link} href={supplementHref(supplement)} size="sm" c="brown.7">
                {supplement.name}
              </Anchor>
              <Text size="sm" c="dimmed">
                {nation.name}
              </Text>
            </Breadcrumbs>
          )}

          <Group justify="space-between" align="flex-end" wrap="wrap" gap="md">
            <Group gap="md" wrap="nowrap" align="center" style={{ flex: "1 1 360px", minWidth: 0 }}>
              {/* The side's own flag, for a list built for one (the Wars of the Roses' roses) */}
              {rosterFlag(nation, roster) && (
                <span className="army-flag">
                  <img src={rosterFlag(nation, roster)} alt="" />
                </span>
              )}
              <Stack gap={2} style={{ minWidth: 0 }}>
                <Group gap="xs" align="center" wrap="wrap">
                  <Title order={1} className="army-title">
                    {nation.name}
                  </Title>
                  {supplement.community && <CommunityBadge size="md" />}
                </Group>
                <Text size="sm" c="dimmed" className={nation.attribution ? undefined : "app-hidden"}>
                  <span className="app-hidden">{nation.blurb}</span>
                  {nation.attribution && (
                    <>
                      {" "}
                      (Community list by{" "}
                      {nation.attribution.sourceUrl ? (
                        <Anchor href={nation.attribution.sourceUrl} target="_blank" rel="noreferrer" c="brown.7" inherit>
                          {nation.attribution.author}
                        </Anchor>
                      ) : (
                        nation.attribution.author
                      )}
                      )
                    </>
                  )}
                </Text>
              </Stack>
            </Group>
            {/* Switching and clearing sit together: both change which army you're working on */}
            <Group gap="xs" align="flex-end" wrap="nowrap">
              {/* Other armies from the same book; a different book is a breadcrumb away */}
              <Select
                label="Switch army"
                size="sm"
                data={nationOptionsForSupplement}
                value={nation.id}
                onChange={handleNationChange}
                w={250}
                allowDeselect={false}
                leftSection={
                  nation.flagFile || nation.flagFiles?.[0] ? (
                    <FlagIcon src={(nation.flagFile ?? nation.flagFiles?.[0])!} alt="" />
                  ) : undefined
                }
                renderOption={({ option }) => {
                  const flag = (option as { flagFile?: string }).flagFile;
                  return (
                    <Group gap="xs" wrap="nowrap">
                      {flag && <FlagIcon src={flag} alt="" />}
                      <span>{option.label}</span>
                    </Group>
                  );
                }}
              />
              {/* Everything about the list itself: start another, open another, copy, clear or delete it */}
              <Menu
                position="bottom-end"
                width={300}
                shadow="md"
                onOpen={() => setOtherLists(listSavedFor(nationId).filter((l) => l.id !== listId))}
              >
                <Menu.Target>
                  <Button variant="default" size="sm" h={36} rightSection={<IconChevronDown size={16} />}>
                    Lists
                  </Button>
                </Menu.Target>
                <Menu.Dropdown>
                  <Menu.Item leftSection={<IconPlus size={16} />} onClick={() => openList(newListId())}>
                    New {nation.name} list
                  </Menu.Item>
                  <Menu.Item leftSection={<IconCopy size={16} />} onClick={handleDuplicate} disabled={!isSaved}>
                    Duplicate this list
                  </Menu.Item>
                  {nationForces.length > 0 && (
                    <>
                      <Menu.Divider />
                      <Menu.Label>Start from a historical force</Menu.Label>
                      {nationForces.slice(0, 6).map(({ battle, force }) => (
                        <Menu.Item
                          key={force.id}
                          component={Link}
                          href={forceHref(battle, force)}
                          leftSection={<IconBook2 size={16} />}
                          rightSection={
                            <Text size="xs" c="dimmed">
                              {battle.name}
                            </Text>
                          }
                        >
                          <Text size="sm" truncate maw={150}>
                            {force.name}
                          </Text>
                        </Menu.Item>
                      ))}
                      {nationForces.length > 6 && (
                        <Menu.Item component={Link} href={HISTORICAL_FORCES_PATH}>
                          All historical forces
                        </Menu.Item>
                      )}
                    </>
                  )}
                  {otherLists.length > 0 && (
                    <>
                      <Menu.Divider />
                      <Menu.Label>Your other {nation.name} lists</Menu.Label>
                      {otherLists.slice(0, 6).map((l) => (
                        <Menu.Item
                          key={l.id}
                          onClick={() => openList(l.id)}
                          rightSection={
                            <Text size="xs" c="dimmed">
                              {rosterTotal(nation, l.roster)} pts
                            </Text>
                          }
                        >
                          <Text size="sm" truncate maw={170}>
                            {l.roster.armyName.trim() || "Unnamed army"}
                          </Text>
                        </Menu.Item>
                      ))}
                    </>
                  )}
                  <Menu.Divider />
                  <Menu.Item leftSection={<IconFolder size={16} />} component={Link} href="/armies">
                    All my armies
                  </Menu.Item>
                  <Menu.Divider />
                  <Menu.Item
                    color="red"
                    leftSection={<IconEraser size={16} />}
                    onClick={() => setConfirming("clear")}
                    disabled={!hasUnits}
                  >
                    Clear army
                  </Menu.Item>
                  <Menu.Item
                    color="red"
                    leftSection={<IconTrash size={16} />}
                    onClick={() => setConfirming("delete")}
                    disabled={!isSaved}
                  >
                    Delete list
                  </Menu.Item>
                </Menu.Dropdown>
              </Menu>
            </Group>
          </Group>
        </Stack>
      </Container>

      {/* Held back until the saved army is read, so it doesn't flash up empty first */}
      {listId && roster.nationId === nationId && (
        <Container size="xl" py="lg">
          {sourceForce && sourceBattle && (
            <div className="force-origin-wrap">
              <ForceOrigin force={sourceForce} battle={sourceBattle} onReset={() => setConfirming("reset")} />
            </div>
          )}
          <Grid gap="lg">
            <Grid.Col span={{ base: 12, md: 7 }}>
              {/* An Antares army is squads under a selector, not brigades, and has no allied contingents */}
              {nation.antares && roster.antares ? (
                <AntaresBoard key={listId} nation={nation} roster={roster} onChange={setRoster} />
              ) : (
                <>
                  <BrigadeBoard
                    key={listId}
                    nation={periodNation}
                    roster={roster}
                    onChange={setRoster}
                    startCollapsed={Boolean(forceParam)}
                    missing={sourceForce?.missing}
                  />
                  <div className="allies-wrap">
                    <AlliedContingents nation={periodNation} roster={roster} onChange={setRoster} />
                  </div>
                </>
              )}
            </Grid.Col>
            <Grid.Col span={{ base: 12, md: 5 }}>
              {/* An invisible copy of the "Army command" heading, so on wide screens the roster card's top
                  lines up with the command box beside it rather than with the heading */}
              <div className="roster-align" aria-hidden>
                <Title order={2} className="builder-heading">
                  &nbsp;
                </Title>
              </div>
              {/* Only the roster follows you down the page; the reference notes sit below the builder */}
              <div ref={stickyRef} style={{ position: "sticky", top: stickyTop }}>
                {nation.antares && roster.antares ? (
                  <AntaresRosterPanel
                    nation={nation}
                    roster={roster}
                    onChange={setRoster}
                    onRename={(armyName) => setRoster({ ...roster, armyName })}
                  />
                ) : (
                  <RosterPanel
                    nation={periodNation}
                    roster={roster}
                    onRename={(armyName) => setRoster({ ...roster, armyName })}
                  />
                )}
                <Text size="xs" c="dimmed" mt="xs" ta="center">
                  Saved as you go, in this browser on this device only.{" "}
                  <Anchor component={Link} href="/armies" inherit c="brown.7">
                    My armies
                  </Anchor>
                </Text>
              </div>
            </Grid.Col>
          </Grid>

          <div className="list-notes-wrap">
            <ForceOrgNotes nation={nation} />
          </div>
          {!nation.antares && <RosterBar nation={periodNation} roster={roster} />}
        </Container>
      )}
    </>
  );
}
