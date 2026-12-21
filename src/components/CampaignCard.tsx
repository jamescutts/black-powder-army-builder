import Link from "next/link";
import { Badge, Card, Group, Stack, Text } from "@mantine/core";
import type { CampaignBook, CampaignSummary } from "@/data/battles";
import type { HistoricalCampaign } from "@/data/types";
import { campaignHref } from "@/lib/forces";
import { artStyle } from "./artStyle";
import { CommunityBadge } from "./CommunityBadge";

/** A campaign's painting across the top of its card; `short` for a shallower strip of it, as on the home page */
export function CampaignArt({ art, short }: { art: HistoricalCampaign["art"]; short?: boolean }) {
  return (
    <div className="home-card-photo" data-short={short || undefined} data-empty={!art || undefined}>
      {art && (
        <img src={art.src} alt={`${art.title}, ${art.artist}`} loading="lazy" style={artStyle(art)} />
      )}
    </div>
  );
}

/** A campaign's card: its painting, dates, summary and sides, opening the campaign's own page */
export function CampaignCard({ c }: { c: CampaignSummary }) {
  if (c.soon) {
    return (
      <Card withBorder radius="md" padding={0} className="home-card campaign-soon">
        <CampaignArt art={c.art} />
        <Stack gap={6} p="lg" pb={0}>
          <Text ff="heading" fw={600} fz={24} lh={1.2} c="brown.8">
            {c.name}
          </Text>
          <Text size="sm" fw={600} c="brown.8">
            {c.subtitle ? `${c.subtitle} · ${c.dates}` : c.dates}
          </Text>
          <Text size="sm" c="brown.9" style={{ lineHeight: 1.55 }}>
            {c.summary}
          </Text>
          <CampaignBooks books={c.books} />
        </Stack>
        <Group justify={c.sides ? "space-between" : "flex-end"} align="flex-end" gap="sm" p="lg" style={{ marginTop: "auto" }}>
          {c.sides && <CampaignSides sides={c.sides} />}
          <Badge color="gray" variant="light" size="lg" style={{ marginLeft: "auto" }}>
            Coming soon
          </Badge>
        </Group>
      </Card>
    );
  }
  return (
    <Card withBorder radius="md" padding={0} className="picker-card home-card saved-list-card">
      {/* A painting across the top, as the book cards on the home page have */}
      <CampaignArt art={c.art} />
      <Stack gap={6} p="lg" pb={0}>
        {/* The card's link: it covers the whole card (see .saved-list-link) */}
        <Link href={campaignHref(c.id)} className="saved-list-link">
          <Text ff="heading" fw={600} fz={24} lh={1.2} c="brown.8">
            {c.name}
          </Text>
        </Link>
        <Text size="sm" fw={600} c="brown.8">
          {c.subtitle ? `${c.subtitle} · ${c.dates}` : c.dates}
        </Text>
        <Text size="sm" c="brown.9" style={{ lineHeight: 1.55 }}>
          {c.summary}
        </Text>
        <CampaignBooks books={c.books} />
      </Stack>
      {/* Its sides' flags at its foot, with "Forces to come" beside them while it has none, where a campaign
          still to come has its "Coming soon" */}
      {(c.sides || c.forces === 0) && (
        <Group justify={c.sides ? "space-between" : "flex-end"} align="flex-end" gap="sm" p="lg" style={{ marginTop: "auto" }}>
          {c.sides && <CampaignSides sides={c.sides} />}
          {c.forces === 0 && (
            <Badge color="gray" variant="light" size="lg" style={{ marginLeft: "auto" }}>
              Forces to come
            </Badge>
          )}
        </Group>
      )}
    </Card>
  );
}

/** A campaign's two sides, as rows of their nations' flags with "against" between them */
export function CampaignSides({ sides }: { sides: NonNullable<HistoricalCampaign["sides"]> }) {
  return (
    <div className="campaign-sides">
      {sides.map((side, i) => (
        <Group key={side.name} gap={6} wrap="nowrap" className="campaign-side">
          {i > 0 && (
            <Text span fz={13} fs="italic" c="brown.8" mr={2}>
              against
            </Text>
          )}
          <Group gap={5} wrap="wrap" role="img" aria-label={`${side.name}: ${side.flags.map((f) => f.name).join(", ")}`}>
            {side.flags.map((flag) =>
              flag.src ? (
                <span key={flag.name} className="campaign-flag" title={flag.name}>
                  <img src={flag.src} alt="" />
                </span>
              ) : (
                // A side that flew no flag, by name
                <span key={flag.name} className="campaign-flag-name">
                  {flag.name}
                </span>
              )
            )}
          </Group>
        </Group>
      ))}
    </div>
  );
}

/** The supplements that cover a campaign, e.g. "From A Clash of Eagles and Albion Triumphant: The Hundred Days" */
function CampaignBooks({ books }: { books: CampaignBook[] }) {
  if (books.length === 0) return null;
  return (
    <Text size="xs" c="dimmed" style={{ lineHeight: 1.5 }}>
      From{" "}
      {books.map((b, i) => (
        <span key={b.name}>
          {i > 0 && (i === books.length - 1 ? " and " : ", ")}
          <em>{b.name}</em>
          {b.community && <CommunityBadge size="xs" ml={6} className="book-community-badge" />}
        </span>
      ))}
    </Text>
  );
}
