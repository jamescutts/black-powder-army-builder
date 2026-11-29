import { Badge, Tooltip, type BadgeProps } from "@mantine/core";

/** What the badge means, on hover, focus or a tap */
const MEANING = "Fan-made: written by the Black Powder community, not an official Warlord Games book";

/**
 * Marks a fan-made supplement (Blood in the Sands, Community Lists), as Official marks Warlord Games' books. A span, so
 * it can follow a book's name inside a line of text.
 */
export function CommunityBadge({ size = "sm", ...props }: Omit<BadgeProps, "color" | "variant" | "children">) {
  return (
    <Tooltip label={MEANING} withArrow multiline maw={240} events={{ hover: true, focus: true, touch: true }}>
      <Badge component="span" color="green" variant="light" size={size} {...props}>
        Community
      </Badge>
    </Tooltip>
  );
}
