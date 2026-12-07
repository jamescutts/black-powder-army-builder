import { Badge, Tooltip, type BadgeProps } from "@mantine/core";

/** What the badge means, on hover, focus or a tap */
const MEANING = "An Epic Battles book, for small-scale figures on stands: each unit says how many stands it is";

/** Marks an Epic Battles book (Revolution!), beside its "Warlord Games" badge or name */
export function EpicBadge({ size = "sm", ...props }: Omit<BadgeProps, "color" | "variant" | "children">) {
  return (
    <Tooltip label={MEANING} withArrow multiline maw={240} events={{ hover: true, focus: true, touch: true }}>
      <Badge component="span" color="brown" variant="filled" size={size} {...props}>
        Epic Battles
      </Badge>
    </Tooltip>
  );
}
