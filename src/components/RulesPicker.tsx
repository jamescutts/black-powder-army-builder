"use client";

import Link from "next/link";
import { Badge, Card, Container, Group, SimpleGrid, Stack, Text, Title } from "@mantine/core";
import { ARTWORK } from "@/data/artwork";
import { artStyle } from "./artStyle";

/** A rule set as its card shows it, counted on the server so the page doesn't send every army list */
export interface RulesPickerRuleset {
  id: string;
  name: string;
  era: string;
  blurb: string;
  href: string;
  supplements: number;
  upcoming: number;
  armies: number;
}

/**
 * The rule sets, in the supplement picker's style (components/SupplementNationPicker.tsx), each card going
 * straight to its own page of supplements, under the same painting as its card on the home page
 */
export function RulesPicker({ rulesets }: { rulesets: RulesPickerRuleset[] }) {
  return (
    <Container size="lg" className="picker-page">
      <Stack gap={48} className="picker-stack">
        <Stack gap={6} align="center" ta="center" maw={640} mx="auto">
          <Title order={1} fz={{ base: 26, sm: 32 }} fw={600} c="brown.7" lh={1.2} className="picker-title">
            Rules
          </Title>
          <Text c="dimmed" style={{ lineHeight: 1.6 }} className="picker-intro">
            Warlord Games&apos; mass-battle rules, from the ancient world to the age of the rifle. Choose a rule set, then
            a supplement and the army you want to build.
          </Text>
        </Stack>

        <Stack gap="md">
          <Title order={3} fz={18} fw={600} c="brown.8" ta="center">
            Choose a rule set
          </Title>
          <SimpleGrid cols={{ base: 1, sm: 3 }} spacing="md">
            {rulesets.map((r) => (
              <Card key={r.id} component={Link} href={r.href} withBorder radius="md" padding={0} className="picker-card home-card">
                <div className="home-card-photo" data-empty={!ARTWORK[r.id] || undefined}>
                  {ARTWORK[r.id] && (
                    <img
                      src={ARTWORK[r.id].src}
                      alt={`${ARTWORK[r.id].title}, ${ARTWORK[r.id].artist}`}
                      loading="lazy"
                      style={artStyle(ARTWORK[r.id])}
                    />
                  )}
                </div>
                <Stack gap={6} align="center" p="lg" style={{ flex: 1 }}>
                  <Text size="xs" c="brown.6" fw={600} tt="uppercase" ta="center" style={{ letterSpacing: "0.06em" }}>
                    {r.era}
                  </Text>
                  <Text fw={600} fz="lg" c="brown.9" ta="center" style={{ lineHeight: 1.3 }}>
                    {r.name}
                  </Text>
                  <Text size="xs" c="dimmed" ta="center" style={{ lineHeight: 1.5 }}>
                    {r.blurb}
                  </Text>
                  <Group gap={6} justify="center" mt={4}>
                    {/* Every rule set here is Warlord's, badged as its books are on its own page */}
                    <Badge color="brown" variant="filled" size="sm">
                      Warlord Games
                    </Badge>
                    {r.supplements > 0 ? (
                      <>
                        <Badge color="brown" variant="light" size="sm">
                          {r.supplements} {r.supplements === 1 ? "supplement" : "supplements"}
                        </Badge>
                        <Badge color="brown" variant="light" size="sm">
                          {r.armies} army {r.armies === 1 ? "list" : "lists"}
                        </Badge>
                      </>
                    ) : (
                      <Badge color="gray" variant="light" size="sm">
                        {r.upcoming} {r.upcoming === 1 ? "supplement" : "supplements"} coming soon
                      </Badge>
                    )}
                  </Group>
                </Stack>
              </Card>
            ))}
          </SimpleGrid>
        </Stack>
      </Stack>
    </Container>
  );
}
