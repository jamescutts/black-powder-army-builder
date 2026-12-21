"""Draws the British Civil Wars regiments' flags as small SVGs, from our reading of each one's description.

A flag is a dict:
  kind     "foot" (an English foot colour: the field, with a St George's cross in the canton unless canton=None),
           "scots" (a Scots colour: the field with a saltire right across it), "cornet" (a troop of horse's
           square flag, fringed), "guidon" (a dragoon troop's swallow-tailed flag), "plain" (just the field)
  field    a colour name from COLOURS, or two for a field "per fess" (top, bottom)
  canton   "george" (the default for foot), "saltire" (a Scots saltire in the canton), None
  saltire  the saltire's colour, for a Scots colour (white by default)
  devices  [(shape, colour, count)], drawn in the fly: star, roundel, lozenge, cross, crescent, flame, ring,
           heart, trefoil, fleur, billet, laurel (one large branch)
  border   a colour for a narrow border, or the fringe of a cornet or guidon
  cross    a colour for a cross right across the field (a cross of St George on an Irish Confederate colour)
  fimbriation  a colour for a narrow edge round that cross
"""

import math

COLOURS = {
    "red": "#b3262f", "crimson": "#9e1b32", "scarlet": "#c8302a", "carnation": "#e07b6a",
    "blue": "#24458f", "sky": "#6f9fd2", "white": "#f6f2e6", "yellow": "#e9c540", "gold": "#d1a12f",
    "green": "#2f6b3a", "seagreen": "#3f8a78", "black": "#24211f", "tawny": "#c2702c", "orange": "#e08a2a",
    "purple": "#5d2d6f", "murrey": "#7a2638", "grey": "#9b9a96", "silver": "#cfd2d4", "buff": "#e3c992",
    "russet": "#8a4b2a", "fillemot": "#c4973a", "ermine": "#f6f2e6", "pink": "#e6a0b0",
}

W, H = 60, 40


def c(name):
    return COLOURS[name]


def star(cx, cy, r, fill):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.42
        pts.append(f"{cx + rr * math.cos(a):.2f},{cy + rr * math.sin(a):.2f}")
    return f'<polygon points="{" ".join(pts)}" fill="{fill}"/>'


def device(shape, cx, cy, r, fill):
    if shape == "star":
        return star(cx, cy, r, fill)
    if shape == "roundel":
        return f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r * 0.75:.2f}" fill="{fill}"/>'
    if shape == "ring":
        return f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r * 0.65:.2f}" fill="none" stroke="{fill}" stroke-width="{r * 0.3:.2f}"/>'
    if shape == "lozenge":
        return (f'<polygon points="{cx:.2f},{cy - r:.2f} {cx + r * 0.65:.2f},{cy:.2f} {cx:.2f},{cy + r:.2f} '
                f'{cx - r * 0.65:.2f},{cy:.2f}" fill="{fill}"/>')
    if shape == "billet":
        return f'<rect x="{cx - r * 0.4:.2f}" y="{cy - r * 0.75:.2f}" width="{r * 0.8:.2f}" height="{r * 1.5:.2f}" fill="{fill}"/>'
    if shape == "cross":
        t = r * 0.32
        return (f'<rect x="{cx - t:.2f}" y="{cy - r:.2f}" width="{2 * t:.2f}" height="{2 * r:.2f}" fill="{fill}"/>'
                f'<rect x="{cx - r:.2f}" y="{cy - t:.2f}" width="{2 * r:.2f}" height="{2 * t:.2f}" fill="{fill}"/>')
    if shape == "crescent":
        r = r * 1.3
        return (f'<path d="M{cx - r * 0.8:.2f},{cy - r * 0.2:.2f} A{r:.2f},{r:.2f} 0 0 0 {cx + r * 0.8:.2f},{cy - r * 0.2:.2f} '
                f'A{r * 0.8:.2f},{r * 0.7:.2f} 0 0 1 {cx - r * 0.8:.2f},{cy - r * 0.2:.2f}Z" fill="{fill}"/>')
    if shape == "heart":
        return (f'<path d="M{cx:.2f},{cy + r * 0.8:.2f} C{cx - r * 1.2:.2f},{cy - r * 0.1:.2f} {cx - r * 0.5:.2f},{cy - r:.2f} '
                f'{cx:.2f},{cy - r * 0.35:.2f} C{cx + r * 0.5:.2f},{cy - r:.2f} {cx + r * 1.2:.2f},{cy - r * 0.1:.2f} '
                f'{cx:.2f},{cy + r * 0.8:.2f}Z" fill="{fill}"/>')
    if shape == "trefoil":
        s = r * 0.38
        return (f'<circle cx="{cx:.2f}" cy="{cy - s:.2f}" r="{s:.2f}" fill="{fill}"/>'
                f'<circle cx="{cx - s:.2f}" cy="{cy + s * 0.4:.2f}" r="{s:.2f}" fill="{fill}"/>'
                f'<circle cx="{cx + s:.2f}" cy="{cy + s * 0.4:.2f}" r="{s:.2f}" fill="{fill}"/>'
                f'<rect x="{cx - s * 0.2:.2f}" y="{cy:.2f}" width="{s * 0.4:.2f}" height="{r:.2f}" fill="{fill}"/>')
    if shape == "fleur":
        return (f'<path d="M{cx:.2f},{cy - r:.2f} C{cx + r * 0.35:.2f},{cy - r * 0.5:.2f} {cx + r * 0.3:.2f},{cy:.2f} {cx:.2f},{cy + r * 0.2:.2f} '
                f'C{cx - r * 0.3:.2f},{cy:.2f} {cx - r * 0.35:.2f},{cy - r * 0.5:.2f} {cx:.2f},{cy - r:.2f}Z" fill="{fill}"/>'
                f'<path d="M{cx - r * 0.15:.2f},{cy + r * 0.1:.2f} C{cx - r * 0.9:.2f},{cy - r * 0.6:.2f} {cx - r:.2f},{cy + r * 0.5:.2f} {cx - r * 0.3:.2f},{cy + r * 0.5:.2f}Z" fill="{fill}"/>'
                f'<path d="M{cx + r * 0.15:.2f},{cy + r * 0.1:.2f} C{cx + r * 0.9:.2f},{cy - r * 0.6:.2f} {cx + r:.2f},{cy + r * 0.5:.2f} {cx + r * 0.3:.2f},{cy + r * 0.5:.2f}Z" fill="{fill}"/>'
                f'<rect x="{cx - r * 0.5:.2f}" y="{cy + r * 0.25:.2f}" width="{r:.2f}" height="{r * 0.22:.2f}" fill="{fill}"/>'
                f'<path d="M{cx - r * 0.12:.2f},{cy + r * 0.45:.2f} L{cx:.2f},{cy + r:.2f} L{cx + r * 0.12:.2f},{cy + r * 0.45:.2f}Z" fill="{fill}"/>')
    if shape == "scroll":
        # A motto's scroll, across the middle of a cornet
        return (f'<path d="M8,{cy - 3:.2f} Q{W / 2},{cy - 7:.2f} {W - 8},{cy - 3:.2f} L{W - 8},{cy + 3:.2f} '
                f'Q{W / 2},{cy - 1:.2f} 8,{cy + 3:.2f}Z" fill="{fill}"/>')
    if shape == "laurel":
        # A laurel branch, large across the field: a curving stem with paired leaves
        leaves = []
        for i in range(6):
            t = i / 5
            x, y = 14 + 32 * t, 30 - 18 * t + 6 * t * t
            for side in (-1, 1):
                leaves.append(f'<ellipse cx="{x + side * 1.6:.2f}" cy="{y - 2.4 * side:.2f}" rx="3" ry="1.3" '
                              f'transform="rotate({-30 + side * 35} {x + side * 1.6:.2f} {y - 2.4 * side:.2f})" fill="{fill}"/>')
        return (f'<path d="M12,32 Q30,16 48,14" stroke="{fill}" stroke-width="1.2" fill="none"/>' + "".join(leaves))
    if shape == "flame":
        # A Major's "flame" or pile wavy, from the canton across the field
        return (f'<path d="M24,6 C34,10 38,14 50,20 C40,18 36,20 30,17 C34,22 30,24 24,18Z" fill="{fill}"/>')
    raise ValueError(shape)


def positions(n, x0, y0, x1, y1):
    """Where n devices go in the fly, in the pattern the colours used (two, three in a triangle, and so on)"""
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    dx, dy = (x1 - x0) / 4, (y1 - y0) / 4
    if n == 1:
        return [(cx, cy)]
    if n == 2:
        return [(cx - dx, cy - dy * 0.6), (cx + dx, cy + dy * 0.6)]
    if n == 3:
        return [(cx - dx, cy - dy), (cx + dx, cy - dy), (cx, cy + dy)]
    if n == 4:
        return [(cx - dx, cy - dy), (cx + dx, cy - dy), (cx - dx, cy + dy), (cx + dx, cy + dy)]
    if n == 5:
        return [(cx - dx * 1.2, cy - dy), (cx + dx * 1.2, cy - dy), (cx, cy), (cx - dx * 1.2, cy + dy), (cx + dx * 1.2, cy + dy)]
    # Six or more: two rows
    top = (n + 1) // 2
    out = []
    for row, count in ((0, top), (1, n - top)):
        for i in range(count):
            out.append((x0 + (x1 - x0) * (i + 0.5) / count, y0 + (y1 - y0) * (0.3 + 0.4 * row)))
    return out


def svg(spec):
    kind = spec.get("kind", "foot")
    field = spec["field"]
    parts = []
    clip = None
    if kind == "guidon":
        clip = f"M0,0 H{W} L{W * 0.72},{H / 2} L{W},{H} H0Z"
    if kind == "gyronny":
        # Eight gyrons from the middle, alternating the field's two colours
        cx, cy = W / 2, H / 2
        corners = [(0, 0), (cx, 0), (W, 0), (W, cy), (W, H), (cx, H), (0, H), (0, cy)]
        for i in range(8):
            (x0, y0), (x1, y1) = corners[i], corners[(i + 1) % 8]
            parts.append(f'<polygon points="{cx},{cy} {x0},{y0} {x1},{y1}" fill="{c(field[i % 2])}"/>')
    elif isinstance(field, (list, tuple)):
        parts.append(f'<rect width="{W}" height="{H / 2}" fill="{c(field[0])}"/>')
        parts.append(f'<rect y="{H / 2}" width="{W}" height="{H / 2}" fill="{c(field[1])}"/>')
    else:
        parts.append(f'<rect width="{W}" height="{H}" fill="{c(field)}"/>')
    if field == "ermine":
        for x in range(6, W, 12):
            for y in range(6, H, 12):
                parts.append(f'<path d="M{x},{y} l-1.2,3 h2.4Z" fill="#222"/><circle cx="{x}" cy="{y - 0.6}" r="0.8" fill="#222"/>')
    if spec.get("fimbriation"):
        # A narrow edge round the cross, so a red cross shows on a red field
        col = c(spec["fimbriation"])
        parts.append(f'<rect x="{W / 2 - 6}" width="12" height="{H}" fill="{col}"/><rect y="{H / 2 - 6}" width="{W}" height="12" fill="{col}"/>')
    if spec.get("cross"):
        col = c(spec["cross"])
        parts.append(f'<rect x="{W / 2 - 4}" width="8" height="{H}" fill="{col}"/><rect y="{H / 2 - 4}" width="{W}" height="8" fill="{col}"/>')
    if kind == "scots":
        col = c(spec.get("saltire", "white"))
        parts.append(f'<path d="M0,0 L{W},{H} M{W},0 L0,{H}" stroke="{col}" stroke-width="7"/>')
    canton = spec.get("canton", "george" if kind == "foot" else None)
    cw, ch = 24, 16
    if canton == "george":
        parts.append(f'<rect width="{cw}" height="{ch}" fill="{c("white")}"/>'
                     f'<rect x="{cw / 2 - 2}" width="4" height="{ch}" fill="{c("red")}"/>'
                     f'<rect y="{ch / 2 - 2}" width="{cw}" height="4" fill="{c("red")}"/>')
    elif canton == "saltire":
        parts.append(f'<rect width="{cw}" height="{ch}" fill="{c("blue")}"/>'
                     f'<path d="M0,0 L{cw},{ch} M{cw},0 L0,{ch}" stroke="{c("white")}" stroke-width="3"/>')
    devices = spec.get("devices", [])
    if devices:
        # Each kind of device in turn, in the fly beyond the canton, or across the field without one
        x0, y0 = (cw + 2, 2) if canton else (4, 4)
        x1, y1 = W - (14 if kind == "guidon" else 3), H - 3
        if canton:
            y0 = 2
        if kind == "gyronny" or (kind in ("cornet", "plain") and not canton):
            x0, y0, x1, y1 = 4, 4, W - 4, H - 4
        total = sum(n for s, _, n in devices if s not in ("flame", "laurel"))
        r = (9 if kind == "gyronny" else 4.6) if total <= 2 else 3.8 if total <= 4 else 3.0
        spots = positions(total, x0, y0, x1, y1) if total else []
        i = 0
        for shape, colour, n in devices:
            if shape in ("flame", "laurel"):
                parts.append(device(shape, 0, 0, 0, c(colour)))
                continue
            for _ in range(n):
                x, y = spots[i]
                parts.append(device(shape, x, y, r, c(colour)))
                i += 1
    if spec.get("border"):
        bw = 3 if kind in ("cornet", "guidon") else 2
        col = c(spec["border"])
        if clip:
            parts.append(f'<path d="{clip}" fill="none" stroke="{col}" stroke-width="{bw * 2}" stroke-dasharray="1.5 1"/>')
        else:
            parts.append(f'<rect x="{bw / 2}" y="{bw / 2}" width="{W - bw}" height="{H - bw}" fill="none" stroke="{col}" '
                         f'stroke-width="{bw}"{" stroke-dasharray=\"1.5 1\"" if kind == "cornet" else ""}/>')
    body = "".join(parts)
    if clip:
        body = f'<clipPath id="g"><path d="{clip}"/></clipPath><g clip-path="url(#g)">{body}</g>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W * 3}" height="{H * 3}">{body}</svg>\n'
