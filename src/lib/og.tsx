// Sharing images (Open Graph cards): dark brown like the header, the site name in its script, and the page's
// own title in Spectral, with the paintings, portraits and flags the site already shows beside it. Rendered at
// build time by the opengraph-image files (the Worker can't draw them: it has no fonts or files to read).
//
// Paintings fill the card's right-hand side, fading into the brown under the text; each card is saved as a JPEG of
// under about 120KB (see render).

import { readFile } from "node:fs/promises";
import { createRequire } from "node:module";
import { join } from "node:path";
import type { ReactNode } from "react";
import { ImageResponse } from "next/og";

export const OG_SIZE = { width: 1200, height: 630 };

const INK = "#33200f";
const CREAM = "#f2ecd6";
const GOLD = "#e0bf74";
const FRAME = "rgba(242, 236, 214, 0.3)";

const fontFile = (name: string) => readFile(join(process.cwd(), "src/app/og-fonts", name));

async function fonts() {
  const [spectral, tangerine] = await Promise.all([
    fontFile("Spectral-SemiBold.ttf"),
    fontFile("Tangerine-Bold.ttf"),
  ]);
  return [
    { name: "Spectral", data: spectral, weight: 600 as const, style: "normal" as const },
    { name: "Tangerine", data: tangerine, weight: 700 as const, style: "normal" as const },
  ];
}

/**
 * The card drawn, then saved as a JPEG: as the PNG the renderer makes, a card with a painting is well over a
 * megabyte, too big for some apps' link previews (WhatsApp's) and for hundreds of them among the Worker's files.
 * sharp (installed with Next) does it at build time; it's loaded so the bundlers can't follow it, keeping it out of
 * the Worker, which never draws a card (OpenNext serves the ones built). Without it the PNG is sent as it is.
 */
async function render(card: React.ReactElement) {
  const png = await new ImageResponse(card, { ...OG_SIZE, fonts: await fonts() }).arrayBuffer();
  const jpeg = await toJpeg(Buffer.from(png));
  return new Response(new Uint8Array(jpeg ?? png), {
    headers: { "Content-Type": jpeg ? "image/jpeg" : "image/png" },
  });
}

/** The image type every card is served as (see render) */
export const OG_TYPE = "image/jpeg";

/**
 * sharp, required from the project's own node_modules, by a require neither Turbopack nor OpenNext's esbuild follows,
 * so it isn't bundled into the Worker
 */
// eslint-disable-next-line @typescript-eslint/no-explicit-any
const loadSharp = (): any => createRequire(join(process.cwd(), "package.json"))("sharp");

async function toJpeg(png: Buffer): Promise<Buffer | undefined> {
  try {
    return await loadSharp()(png).jpeg({ quality: 82, mozjpeg: true }).toBuffer();
  } catch (error) {
    console.warn("Sharing image left as PNG: sharp couldn't make a JPEG of it", error);
    return undefined;
  }
}

/* ---- Pictures from /public, as data addresses the renderer can draw ---- */

/** An image from /public, with its own size where it's a JPEG or PNG (the renderer can't draw WebP) */
interface Picture {
  src: string;
  width?: number;
  height?: number;
}

const readPublic = (publicPath: string) => readFile(join(process.cwd(), "public", publicPath.replace(/^\//, "")));

/** The pixel size of a PNG (from its header) or a JPEG (from its first frame marker) */
function pixelSize(file: Buffer): { width: number; height: number } | undefined {
  if (file.readUInt32BE(0) === 0x89504e47) return { width: file.readUInt32BE(16), height: file.readUInt32BE(20) };
  if (file[0] !== 0xff || file[1] !== 0xd8) return undefined;
  let at = 2;
  while (at < file.length - 9) {
    if (file[at] !== 0xff) return undefined;
    const marker = file[at + 1];
    // Start-of-frame markers, bar the DHT, JPG and DAC ones that share their range
    if (marker >= 0xc0 && marker <= 0xcf && marker !== 0xc4 && marker !== 0xc8 && marker !== 0xcc) {
      return { height: file.readUInt16BE(at + 5), width: file.readUInt16BE(at + 7) };
    }
    at += 2 + file.readUInt16BE(at + 2);
  }
  return undefined;
}

const TYPES: Record<string, string> = { png: "image/png", jpg: "image/jpeg", jpeg: "image/jpeg", svg: "image/svg+xml" };

/** An image from /public as a data address, or undefined for a type the renderer can't draw */
async function picture(publicPath: string | undefined): Promise<Picture | undefined> {
  const type = publicPath && TYPES[publicPath.split(".").pop()!.toLowerCase()];
  if (!publicPath || !type) return undefined;
  const file = await readPublic(publicPath);
  return { src: `data:${type};base64,${file.toString("base64")}`, ...pixelSize(file) };
}

/** How a flag looks, small: two flags that look the same give the same (sharp draws it; else its file must match) */
async function lookOf(pic: Picture): Promise<string> {
  try {
    const sharp = loadSharp();
    const file = Buffer.from(pic.src.split(",")[1], "base64");
    // An SVG drawn about 96px across first (its own size may be a few pixels, smudging its edges), then made tiny
    // and its colours coarse, so only what shows is compared
    const { width = 96 } = await sharp(file).metadata();
    const drawn = pic.src.startsWith("data:image/svg") ? sharp(file, { density: (72 * 96) / width }) : sharp(file);
    const pixels: Buffer = await drawn.resize(12, 8, { fit: "fill" }).removeAlpha().raw().toBuffer();
    return Buffer.from(pixels.map((v) => v >> 5)).toString("base64");
  } catch {
    return pic.src;
  }
}

/** Flags drawn, each look once: two lists can fly the same flag from files of their own (Poland and the Duchy of Warsaw) */
async function distinctFlags(paths: string[]): Promise<Picture[]> {
  const pics = (await Promise.all(paths.map(picture))).filter((p): p is Picture => !!p);
  const looks = await Promise.all(pics.map(lookOf));
  return pics.filter((_, i) => looks.indexOf(looks[i]) === i);
}

/** A painting or portrait as the site's data gives it: its file, and how to frame it (data/types.ts HistoricalArt) */
export interface Art {
  src: string;
  focus?: string;
  crop?: number[];
  arms?: boolean;
}

/** Whether the card can draw it: a JPEG or PNG of the site's own (one painting is WebP, and a few are on Commons) */
export const drawable = (art: Art | undefined): art is Art => !!art && /^\/.*\.(jpe?g|png)$/i.test(art.src);

const KEYWORDS: Record<string, number> = { left: 0, top: 0, center: 50, right: 100, bottom: 100 };

/** A CSS object-position ("50% 20%", "center 40%", "top") as percentages across and down */
function focusOf(focus = "50% 50%"): [number, number] {
  const [x, y] = focus
    .trim()
    .split(/\s+/)
    .map((v) => KEYWORDS[v] ?? parseFloat(v));
  // One keyword alone says only which way: "top" is the middle across, at the top
  if (y === undefined && (focus.trim() === "top" || focus.trim() === "bottom")) return [50, x];
  return [Number.isFinite(x) ? x : 50, Number.isFinite(y) ? y : 50];
}

/**
 * A picture cut to fill a box, as CSS's object-fit: cover would, trimmed first by its crop and kept in view by its
 * focus (object-position percentages). Drawn as an image placed inside a box that clips it, since the renderer
 * can't crop an image itself.
 */
function Cover({
  pic,
  art,
  width,
  height,
  style,
}: {
  pic: Picture;
  art?: Art;
  width: number;
  height: number;
  style?: React.CSSProperties;
}) {
  const natW = pic.width ?? width;
  const natH = pic.height ?? height;
  const [l = 0, t = 0, r = 0, b = 0] = art?.crop ?? [];
  const cropW = natW * (1 - (l + r) / 100);
  const cropH = natH * (1 - (t + b) / 100);
  const scale = Math.max(width / cropW, height / cropH);
  const [fx, fy] = focusOf(art?.focus);
  const left = -(natW * (l / 100)) * scale - (cropW * scale - width) * (fx / 100);
  const top = -(natH * (t / 100)) * scale - (cropH * scale - height) * (fy / 100);
  return (
    <div style={{ display: "flex", position: "relative", width, height, overflow: "hidden", ...style }}>
      {/* eslint-disable-next-line @next/next/no-img-element */}
      <img
        src={pic.src}
        alt=""
        width={natW * scale}
        height={natH * scale}
        style={{ position: "absolute", left, top, width: natW * scale, height: natH * scale }}
      />
    </div>
  );
}

/* ---- What every card has ---- */

/** The thin frame inset round every card, as round the site's header */
const Frame = () => (
  <div style={{ display: "flex", position: "absolute", top: 28, left: 28, right: 28, bottom: 28, border: `1.5px solid ${FRAME}` }} />
);

const SiteName = ({ size = 64 }: { size?: number }) => (
  <div style={{ fontFamily: "Tangerine", fontSize: size, lineHeight: 1 }}>Army Builder</div>
);

const Kicker = ({ children }: { children: ReactNode }) => (
  <div style={{ fontSize: 26, color: GOLD, letterSpacing: 3, textTransform: "uppercase" }}>{children}</div>
);

/**
 * The largest title size at which it fits the width in two lines (three at the smallest). Spectral's letters
 * average a little over half their size across; words wrap whole, so a line is counted a little short.
 */
function titleSize(title: string, width: number, sizes = [84, 76, 68, 60, 52, 46]) {
  const words = title.split(/\s+/);
  const lines = (size: number) => {
    const perLine = width / (size * 0.52);
    let count = 1;
    let line = 0;
    for (const w of words) {
      const len = line === 0 ? w.length : line + 1 + w.length;
      if (len > perLine && line > 0) {
        count++;
        line = w.length;
      } else line = len;
    }
    return count;
  };
  return sizes.find((s) => lines(s) <= 2) ?? sizes.find((s) => lines(s) <= 3) ?? sizes[sizes.length - 1];
}

const Title = ({ children, width }: { children: string; width: number }) => {
  const size = titleSize(children, width);
  return <div style={{ fontSize: size, lineHeight: 1.08, marginTop: 12, maxWidth: width }}>{children}</div>;
};

const Flag = ({ src, width }: { src: string; width: number }) => (
  // eslint-disable-next-line @next/next/no-img-element
  <img
    src={src}
    alt=""
    width={width}
    height={(width * 2) / 3}
    style={{ objectFit: "cover", borderRadius: 4, border: "2px solid rgba(242, 236, 214, 0.55)" }}
  />
);

/** A commander's portrait in a gold ring, as the site's cards show them (a coat of arms whole, unringed) */
const Portrait = ({ pic, art, size }: { pic: Picture; art: Art; size: number }) =>
  art.arms ? (
    // eslint-disable-next-line @next/next/no-img-element
    <img src={pic.src} alt="" width={size} height={size} style={{ objectFit: "contain" }} />
  ) : (
    <Cover
      pic={pic}
      art={{ ...art, focus: art.focus ?? "50% 20%" }}
      width={size}
      height={size}
      style={{ borderRadius: size / 2, border: `3px solid ${GOLD}` }}
    />
  );

/* ---- The site card ---- */

/** A few lines of the home page's sample army (components/HomeView.tsx), as the builder shows it */
export interface SampleRoster {
  name: string;
  list: string;
  flag: string;
  commander: { name: string; rating: string; points: number; portrait: string };
  brigades: { brigade: string; units: { name: string; n: number; points: number }[] }[];
  issue: string;
}

/**
 * The site card: the name large in its script, the tagline, the rule sets and what's covered, beside the home page's sample
 * roster, a little tilted as if picked up off the table, to show what the site does
 */
export async function siteCard({
  tagline,
  rulesets,
  stats,
  roster,
}: {
  tagline: string;
  /** The rule sets' names */
  rulesets: string[];
  stats: string;
  roster: SampleRoster;
}) {
  const [flag, portrait] = await Promise.all([picture(roster.flag), picture(roster.commander.portrait)]);
  const total =
    roster.commander.points + roster.brigades.flatMap((b) => b.units).reduce((sum, u) => sum + u.points, 0);
  const SHEET = "#fbf7ec";
  const RULE = "rgba(107, 61, 23, 0.25)";
  const MUTED = "#6b5a44";

  return render(
    <div style={{ width: "100%", height: "100%", display: "flex", background: INK, color: CREAM, fontFamily: "Spectral" }}>
      <Frame />
      <div style={{ display: "flex", flexDirection: "column", justifyContent: "center", width: 680, paddingLeft: 84 }}>
        <div style={{ fontFamily: "Tangerine", fontSize: 150, lineHeight: 0.92 }}>Army Builder</div>
        <div style={{ fontSize: 38, lineHeight: 1.2, marginTop: 12, color: "rgba(242, 236, 214, 0.88)", maxWidth: 560 }}>{tagline}</div>
        <div style={{ fontSize: 28, marginTop: 30, color: GOLD }}>{rulesets.join(" · ")}</div>
        <div style={{ fontSize: 18, marginTop: 10, color: "rgba(242, 236, 214, 0.7)", letterSpacing: 2, textTransform: "uppercase" }}>
          {stats}
        </div>
      </div>

      {/* The roster: a sheet of paper behind, then the builder's list over it */}
      <div style={{ display: "flex", position: "relative", flex: 1, alignItems: "center", justifyContent: "center" }}>
        <div
          style={{
            display: "flex",
            position: "absolute",
            flexDirection: "column",
            gap: 12,
            top: 110,
            left: 0,
            width: 300,
            height: 400,
            padding: 22,
            background: "#fff",
            borderRadius: 6,
            transform: "rotate(-4deg)",
            boxShadow: "0 18px 40px -10px rgba(0, 0, 0, 0.55)",
          }}
        >
          {/* The printed roster, as the home page shows it behind the builder's */}
          <div style={{ fontSize: 18, color: INK }}>{roster.name}</div>
          <div style={{ fontSize: 13, color: MUTED, marginBottom: 6 }}>{`${roster.list} · ${total} pts`}</div>
          {[1, 0.55, 1, 1, 0.55, 1, 1, 0.55].map((w, i) => (
            <div key={i} style={{ display: "flex", width: `${w * 100}%`, height: 7, borderRadius: 4, background: "rgba(107, 61, 23, 0.14)" }} />
          ))}
        </div>
        <div
          style={{
            display: "flex",
            flexDirection: "column",
            width: 400,
            marginLeft: 40,
            borderRadius: 12,
            overflow: "hidden",
            background: SHEET,
            color: INK,
            fontSize: 17,
            transform: "rotate(3deg)",
            boxShadow: "0 24px 48px -12px rgba(0, 0, 0, 0.7)",
          }}
        >
          <div style={{ display: "flex", alignItems: "center", gap: 12, padding: "14px 18px", background: INK, color: CREAM }}>
            {flag && <Flag src={flag.src} width={36} />}
            <div style={{ flex: 1, fontSize: 21 }}>{roster.name}</div>
            <div style={{ fontSize: 15, color: "rgba(242, 236, 214, 0.75)" }}>{roster.list}</div>
          </div>
          <div style={{ display: "flex", flexDirection: "column", padding: "4px 18px 18px" }}>
            <div style={{ display: "flex", alignItems: "center", gap: 12, padding: "12px 0", borderBottom: `1px solid ${RULE}` }}>
              {portrait && (
                <Cover
                  pic={portrait}
                  art={{ src: roster.commander.portrait, focus: "50% 20%" }}
                  width={52}
                  height={52}
                  style={{ borderRadius: 26, border: "2px solid #c99a3c" }}
                />
              )}
              <div style={{ display: "flex", flexDirection: "column", flex: 1 }}>
                <div style={{ fontSize: 19 }}>{roster.commander.name}</div>
                <div style={{ fontSize: 14, color: MUTED }}>{`Army commander · ${roster.commander.rating}`}</div>
              </div>
              <div>{String(roster.commander.points)}</div>
            </div>
            {roster.brigades.map((b) => (
              <div key={b.brigade} style={{ display: "flex", flexDirection: "column" }}>
                <div style={{ fontSize: 17, color: "#6b3d17", margin: "12px 0 2px" }}>{b.brigade}</div>
                {b.units.map((u) => (
                  <div
                    key={u.name}
                    style={{
                      display: "flex",
                      justifyContent: "space-between",
                      alignItems: "baseline",
                      padding: "2px 0 2px 12px",
                      borderBottom: "1px dashed rgba(107, 61, 23, 0.2)",
                    }}
                  >
                    <div style={{ display: "flex", alignItems: "baseline", gap: 6 }}>
                      {u.name}
                      {u.n > 1 && <span style={{ fontSize: 14, color: MUTED }}>{`×${u.n}`}</span>}
                    </div>
                    <div>{String(u.points)}</div>
                  </div>
                ))}
              </div>
            ))}
            <div style={{ display: "flex", justifyContent: "space-between", marginTop: 12, paddingTop: 8, borderTop: `1px solid ${RULE}` }}>
              <div>{plural(roster.brigades.length, "brigade", "brigades")}</div>
              <div>{`${total} pts total`}</div>
            </div>
            <div
              style={{
                display: "flex",
                flexDirection: "column",
                marginTop: 12,
                padding: "8px 12px",
                borderLeft: "3px solid #c92a2a",
                borderRadius: 6,
                background: "rgba(224, 49, 49, 0.08)",
                fontSize: 15,
                lineHeight: 1.3,
              }}
            >
              <div style={{ display: "flex", alignItems: "center", gap: 8, color: "#a11f1f" }}>
                <div
                  style={{
                    display: "flex",
                    alignItems: "center",
                    justifyContent: "center",
                    width: 18,
                    height: 18,
                    borderRadius: 9,
                    background: "#c92a2a",
                    color: "#fff",
                    fontSize: 13,
                  }}
                >
                  !
                </div>
                1 thing to fix
              </div>
              <div>{roster.issue}</div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

const plural = (n: number, one: string, many: string) => `${n} ${n === 1 ? one : many}`;

/* ---- Painted cards: a painting on the right, the page's name on the left ---- */

/** A commander to show along the foot of a card, with his portrait where there is one */
export interface CardCommander {
  name: string;
  portrait?: Art;
  /** The flags he fought under */
  flags?: string[];
}

/**
 * A page's card with a painting: the painting fills the right of the card and fades into the brown, with the site
 * name, a gold label, the title and a line under it on the left. Along the foot go the commanders, each with his
 * portrait and flags, or else the flags alone (each once, as many as fit, then how many more). Without a painting
 * the flags sit large on the right instead.
 */
export async function artCard({
  art,
  kicker,
  title,
  subtitle,
  flags = [],
  bigFlags = false,
  commanders = [],
}: {
  art?: Art;
  kicker: string;
  title: string;
  subtitle?: string;
  flags?: string[];
  /** The flags are what the card is about (an army's), so drawn large */
  bigFlags?: boolean;
  commanders?: CardCommander[];
}) {
  const painting = drawable(art) ? await picture(art.src) : undefined;
  const shown = commanders.slice(0, 3);
  const people = await Promise.all(
    shown.map(async (c) => ({
      ...c,
      pic: drawable(c.portrait) ? await picture(c.portrait.src) : undefined,
      flagSrcs: (await Promise.all((c.flags ?? []).slice(0, 2).map(picture))).filter((p): p is Picture => !!p),
    }))
  );
  const flagSrcs = await distinctFlags(flags);
  // As many small flags as fit along the foot, the last place given to how many more there are when they don't
  const FLAG_ROOM = 7;
  const rowFlags = bigFlags ? flagSrcs.slice(0, 2) : flagSrcs.length > FLAG_ROOM ? flagSrcs.slice(0, FLAG_ROOM - 1) : flagSrcs;
  const moreFlags = bigFlags ? 0 : flagSrcs.length - rowFlags.length;

  const ART_WIDTH = 700;
  const TEXT_WIDTH = painting ? 600 : flagSrcs.length ? 700 : 1000;

  return render(
    <div style={{ width: "100%", height: "100%", display: "flex", background: INK, color: CREAM, fontFamily: "Spectral" }}>
      {painting && (
        <div style={{ display: "flex", position: "absolute", top: 0, right: 0, width: ART_WIDTH, height: 630 }}>
          <Cover pic={painting} art={art} width={ART_WIDTH} height={630} />
          {/* The fade into the brown, and a little darkening so the frame shows over the painting */}
          <div
            style={{
              display: "flex",
              position: "absolute",
              top: 0,
              left: 0,
              right: 0,
              bottom: 0,
              backgroundImage: `linear-gradient(90deg, ${INK} 0%, rgba(51, 32, 15, 0.85) 18%, rgba(51, 32, 15, 0.25) 48%, rgba(51, 32, 15, 0.1) 100%)`,
            }}
          />
          {/* Darker along the foot, where the commanders' names may run onto the painting */}
          {people.length > 2 && (
            <div
              style={{
                display: "flex",
                position: "absolute",
                left: 0,
                right: 0,
                bottom: 0,
                height: 240,
                backgroundImage: "linear-gradient(180deg, rgba(51, 32, 15, 0) 0%, rgba(51, 32, 15, 0.85) 70%)",
              }}
            />
          )}
        </div>
      )}
      <Frame />

      <div style={{ display: "flex", flexDirection: "column", padding: "62px 72px 60px", width: "100%" }}>
        <SiteName />
        <div style={{ display: "flex", flex: 1, alignItems: "center", justifyContent: "space-between" }}>
          <div style={{ display: "flex", flexDirection: "column", width: TEXT_WIDTH }}>
            <Kicker>{kicker}</Kicker>
            <Title width={TEXT_WIDTH}>{title}</Title>
            {subtitle && <div style={{ fontSize: 32, marginTop: 14, color: "rgba(242, 236, 214, 0.85)" }}>{subtitle}</div>}
          </div>
          {!painting && flagSrcs.length > 0 && (
            <div style={{ display: "flex", flexDirection: "column", gap: 20 }}>
              {flagSrcs.slice(0, 2).map((f, i) => (
                <Flag key={i} src={f.src} width={flagSrcs.length > 1 ? 180 : 240} />
              ))}
            </div>
          )}
        </div>

        {people.length > 0 ? (
          <div style={{ display: "flex", gap: 28 }}>
            {people.map((c) => (
              <div key={c.name} style={{ display: "flex", alignItems: "center", gap: 14, maxWidth: people.length > 2 ? 330 : 420 }}>
                {c.pic && <Portrait pic={c.pic} art={c.portrait!} size={88} />}
                <div style={{ display: "flex", flexDirection: "column", gap: 8 }}>
                  <div style={{ fontSize: people.length > 2 ? 22 : 26, lineHeight: 1.15 }}>{c.name}</div>
                  {c.flagSrcs.length > 0 && (
                    <div style={{ display: "flex", gap: 8 }}>
                      {c.flagSrcs.map((f, i) => (
                        <Flag key={i} src={f.src} width={42} />
                      ))}
                    </div>
                  )}
                </div>
              </div>
            ))}
          </div>
        ) : (
          painting &&
          flagSrcs.length > 0 && (
            <div style={{ display: "flex", gap: 14 }}>
              {rowFlags.map((f, i) => (
                <Flag key={i} src={f.src} width={bigFlags ? 138 : 72} />
              ))}
              {moreFlags > 0 && (
                <div
                  style={{
                    display: "flex",
                    alignItems: "center",
                    justifyContent: "center",
                    width: 72,
                    height: 48,
                    borderRadius: 4,
                    border: "2px solid rgba(242, 236, 214, 0.55)",
                    fontSize: 24,
                  }}
                >
                  {`+${moreFlags}`}
                </div>
              )}
            </div>
          )
        )}
      </div>
    </div>
  );
}

/** A plain card, for what has no painting or flags: the docs, or a page in private preview */
export function pageCard({ kicker, title, flags = [] }: { kicker: string; title: string; flags?: string[] }) {
  return artCard({ kicker, title, flags });
}

/** The card for a page in private preview, which names nothing in it */
export const previewCard = () => pageCard({ kicker: "Not yet published", title: "Private preview" });

/* ---- Several paintings side by side ---- */

/**
 * A card of panels side by side, each a painting with its name and a line under it at its foot, as the home page's
 * doors into the rule sets: for the Rules page
 */
export async function panelsCard({
  kicker,
  title,
  panels,
}: {
  kicker: string;
  title: string;
  panels: { art?: Art; name: string; line: string }[];
}) {
  const pics = await Promise.all(panels.map((p) => (drawable(p.art) ? picture(p.art.src) : undefined)));
  const GAP = 18;
  const PANEL_W = Math.floor((1200 - 2 * 72 - GAP * (panels.length - 1)) / panels.length);
  const PANEL_H = 330;

  return render(
    <div style={{ width: "100%", height: "100%", display: "flex", background: INK, color: CREAM, fontFamily: "Spectral" }}>
      <Frame />
      <div style={{ display: "flex", flexDirection: "column", padding: "62px 72px 60px", width: "100%" }}>
        <div style={{ display: "flex", alignItems: "flex-end", justifyContent: "space-between" }}>
          <div style={{ display: "flex", flexDirection: "column" }}>
            <SiteName />
            <div style={{ fontSize: 60, lineHeight: 1.1, marginTop: 10 }}>{title}</div>
          </div>
          <div style={{ display: "flex", marginBottom: 12 }}>
            <Kicker>{kicker}</Kicker>
          </div>
        </div>
        <div style={{ display: "flex", gap: GAP, marginTop: "auto" }}>
          {panels.map((p, i) => (
            <div
              key={p.name}
              style={{
                display: "flex",
                position: "relative",
                width: PANEL_W,
                height: PANEL_H,
                borderRadius: 10,
                overflow: "hidden",
                border: "2px solid rgba(242, 236, 214, 0.45)",
              }}
            >
              {pics[i] && <Cover pic={pics[i]} art={p.art} width={PANEL_W} height={PANEL_H} />}
              <div
                style={{
                  display: "flex",
                  flexDirection: "column",
                  justifyContent: "flex-end",
                  position: "absolute",
                  top: 0,
                  left: 0,
                  right: 0,
                  bottom: 0,
                  padding: "18px 22px",
                  backgroundImage: "linear-gradient(180deg, rgba(51, 32, 15, 0) 35%, rgba(51, 32, 15, 0.92) 100%)",
                }}
              >
                <div style={{ fontSize: 40, lineHeight: 1.05 }}>{p.name}</div>
                <div style={{ fontSize: 20, marginTop: 6, color: GOLD, letterSpacing: 2, textTransform: "uppercase" }}>{p.line}</div>
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
