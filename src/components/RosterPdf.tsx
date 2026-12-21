// The roster as a PDF of real text, in the site's own type: the roster sheet (RosterSheetView) laid out again
// for paper. Loaded only when someone first downloads one (lib/pdfLibs.ts), with the PDF library.
import { Document, Font, Image, Page, Path, StyleSheet, Svg, Text, View, pdf, type Styles } from "@react-pdf/renderer";
import type { HistoricalArt } from "@/data/types";
import type { RosterSheet, SheetBrigade, SheetCommander, SheetUnit } from "@/lib/rosterSheet";
import type { StatColumn } from "@/data/rulesets";
import { unitsText } from "@/lib/points";

// Cut to the Latin characters the lists use (public/fonts/pdf)
Font.register({
  family: "Garamond",
  fonts: [
    { src: "/fonts/pdf/EBGaramond-400.woff", fontWeight: 400 },
    { src: "/fonts/pdf/EBGaramond-400-italic.woff", fontWeight: 400, fontStyle: "italic" },
    { src: "/fonts/pdf/EBGaramond-600.woff", fontWeight: 600 },
    { src: "/fonts/pdf/EBGaramond-600-italic.woff", fontWeight: 600, fontStyle: "italic" },
    { src: "/fonts/pdf/EBGaramond-700.woff", fontWeight: 700 },
  ],
});
Font.register({ family: "Spectral", src: "/fonts/pdf/Spectral-600.woff", fontWeight: 600 });
// Names are never broken with hyphens
Font.registerHyphenationCallback((word) => [word]);

const INK = "#33200f";
const BROWN = "#a66526";
const BROWN_DARK = "#4d2c11";
const DIM = "#63523a";
const RULE = "#e4d8c4";

const s = StyleSheet.create({
  page: { paddingTop: 30, paddingBottom: 40, paddingHorizontal: 32, fontFamily: "Garamond", fontSize: 9.5, color: INK },
  head: { flexDirection: "row", alignItems: "center", marginBottom: 12 },
  portrait: { width: 56, height: 56, marginRight: 14, position: "relative" },
  portraitImg: { width: 56, height: 56 },
  portraitFlag: { position: "absolute", right: -6, bottom: -2, width: 26, height: 17 },
  flag: { width: 54, height: 36, marginRight: 14, borderRadius: 2 },
  title: { fontFamily: "Spectral", fontWeight: 600, fontSize: 20, lineHeight: 1.2 },
  dim: { color: DIM, fontWeight: 400 },
  // A community list's credit: the builder's green Community-made badge, outlined
  community: { flexDirection: "row", alignItems: "center", marginTop: 3 },
  communityBadge: {
    fontSize: 6.5,
    fontWeight: 700,
    letterSpacing: 0.4,
    color: "#3f5a1e",
    backgroundColor: "#eef3e2",
    borderWidth: 0.75,
    borderColor: "#96b858",
    borderStyle: "solid",
    borderRadius: 6,
    paddingHorizontal: 4,
    paddingTop: 1,
    marginRight: 5,
  },
  total: {
    backgroundColor: BROWN,
    color: "#fff",
    fontWeight: 700,
    fontSize: 12,
    paddingVertical: 5,
    paddingHorizontal: 12,
    borderRadius: 12,
  },
  origin: {
    borderLeftWidth: 3,
    borderLeftColor: "#4b5b7c",
    backgroundColor: "#f1f2f4",
    paddingVertical: 8,
    paddingHorizontal: 12,
    marginBottom: 10,
  },
  kicker: { fontSize: 7.5, fontWeight: 600, letterSpacing: 0.5, color: DIM, textTransform: "uppercase" },
  originName: { fontFamily: "Spectral", fontWeight: 600, fontSize: 11.5, color: BROWN_DARK, marginTop: 1 },
  status: { paddingVertical: 7, paddingHorizontal: 10, marginBottom: 8, borderRadius: 3 },
  statusTitle: { fontWeight: 600, fontSize: 10, marginBottom: 2 },
  card: {
    borderWidth: 0.75,
    borderColor: "#d6c9ad",
    borderTopWidth: 4,
    borderTopColor: BROWN,
    borderRadius: 5,
    paddingTop: 7,
    paddingBottom: 8,
    paddingHorizontal: 11,
    marginBottom: 10,
  },
  cardHead: { flexDirection: "row", justifyContent: "space-between", alignItems: "center" },
  alliesHead: {
    flexDirection: "row",
    justifyContent: "space-between",
    alignItems: "baseline",
    marginTop: 6,
    marginBottom: 4,
    paddingBottom: 2,
    borderBottomWidth: 1,
    borderBottomColor: "#b9a27f",
  },
  cardTitle: { fontFamily: "Spectral", fontWeight: 600, fontSize: 12.5, flexShrink: 1 },
  cmd: {
    flexDirection: "row",
    alignItems: "center",
    paddingVertical: 5,
    borderTopWidth: 0.75,
    borderTopColor: RULE,
  },
  cmdPortrait: { width: 24, height: 24, marginRight: 7 },
  cmdName: { fontWeight: 600, fontStyle: "italic", color: BROWN, fontSize: 10 },
  rules: { fontSize: 8, color: DIM },
  historical: {
    marginTop: 3,
    marginBottom: 2,
    paddingVertical: 4,
    paddingHorizontal: 8,
    borderLeftWidth: 2.5,
    borderLeftColor: "#4b5b7c",
    backgroundColor: "#f1f2f4",
    color: "#24304a",
    fontSize: 8,
  },
  sr: {
    flexDirection: "row",
    alignItems: "center",
    backgroundColor: "#f3e6d6",
    borderRadius: 4,
    paddingVertical: 2,
    paddingHorizontal: 6,
    marginLeft: 8,
  },
  srLabel: { fontSize: 5.5, fontWeight: 600, lineHeight: 1, textTransform: "uppercase", marginRight: 4 },
  srValue: { fontSize: 12, fontWeight: 700, lineHeight: 1 },
  pts: { width: 44, textAlign: "right", fontWeight: 600 },
  row: { flexDirection: "row", paddingVertical: 3.5, borderTopWidth: 0.5, borderTopColor: RULE },
  th: { flexDirection: "row", paddingTop: 5, paddingBottom: 2.5, borderBottomWidth: 0.75, borderBottomColor: "#cdbb9c" },
  thText: { fontSize: 7.5, fontWeight: 600, color: DIM },
  cName: { flex: 1, paddingRight: 6 },
  cType: { width: 60 },
  cStat: { width: 34, textAlign: "center" },
  // Hail Caesar's six stats take the room of Black Powder's four
  cStatNarrow: { width: 24, textAlign: "center" },
  cPts: { width: 28, textAlign: "right" },
  unitName: { fontWeight: 700, fontSize: 9.5 },
  cell: { fontSize: 8.5 },
  regimentBlock: {
    paddingLeft: 8,
    borderLeftWidth: 2.5,
    borderLeftColor: BROWN,
  },
  regiment: {
    paddingBottom: 2,
    fontWeight: 600,
    fontSize: 9.5,
    color: "#6b3d17",
  },
  foot: {
    flexDirection: "row",
    justifyContent: "space-between",
    alignItems: "flex-end",
    borderTopWidth: 0.75,
    borderTopColor: "#d6c9ad",
    paddingTop: 6,
    marginBottom: 10,
  },
  rulesBlock: { flexDirection: "row", flexWrap: "wrap", marginHorizontal: -8 },
  rulesCol: { width: "50%", paddingHorizontal: 8, marginBottom: 8 },
  rulesTitle: { fontFamily: "Spectral", fontWeight: 600, fontSize: 10, color: "#6b3d17", marginBottom: 3 },
  bullet: { flexDirection: "row", marginBottom: 2.5, fontSize: 8 },
  pageFoot: {
    position: "absolute",
    bottom: 18,
    left: 32,
    right: 32,
    flexDirection: "row",
    justifyContent: "space-between",
    fontSize: 7.5,
    color: DIM,
  },
});

/** The pictures, drawn ready for the PDF: SVG flags as PNGs, portraits cut round with their gold rim */
export interface SheetImages {
  flag?: string;
  portraits: Map<string, string>;
  /** The regiments' own flags, by their SVGs' paths */
  regimentFlags: Map<string, string>;
}

function Star() {
  return (
    <Svg width={8} height={8} viewBox="0 0 24 24" style={{ marginRight: 3, marginTop: 1 }}>
      <Path d="M12 2l2.9 6.9 7.1.6-5.4 4.7 1.7 7-6.3-3.9-6.3 3.9 1.7-7L2 9.5l7.1-.6z" fill={BROWN} />
    </Svg>
  );
}

function Bullets({ items }: { items: string[] }) {
  return (
    <View>
      {items.map((item, i) => (
        <View key={i} style={s.bullet} wrap={false}>
          <Text style={{ width: 9 }}>•</Text>
          <Text style={{ flex: 1 }}>{item}</Text>
        </View>
      ))}
    </View>
  );
}

function Commander({
  c,
  img,
  ratingWords,
  noPoints,
}: {
  c: SheetCommander;
  img?: string;
  ratingWords: [string, string];
  noPoints?: boolean;
}) {
  // Beside a portrait with no rules under it, his post takes the second line, level with the picture
  const postBelow = !!img && c.special.length === 0 && !!c.post;
  return (
    <View style={s.cmd} wrap={false}>
      {img && <Image src={img} style={s.cmdPortrait} />}
      <View style={{ flex: 1 }}>
        <View style={{ flexDirection: "row", alignItems: "flex-start" }}>
          <Star />
          <Text style={s.cmdName}>
            {c.name}
            {c.post && !postBelow && <Text style={[s.dim, { fontSize: 9 }]}> · {c.post}</Text>}
          </Text>
        </View>
        {postBelow && <Text style={[s.rules, { marginLeft: 11, fontStyle: "italic" }]}>{c.post}</Text>}
        {c.special.length > 0 && <Text style={[s.rules, { marginLeft: 11 }]}>{c.special.join(", ")}</Text>}
      </View>
      {c.staffRating !== undefined && (
        <View style={s.sr}>
          <View style={{ marginRight: 4 }}>
            <Text style={s.srLabel}>{ratingWords[0]}</Text>
            <Text style={s.srLabel}>{ratingWords[1]}</Text>
          </View>
          <Text style={s.srValue}>{c.staffRating}</Text>
        </View>
      )}
      {/* A general who leads a division has his points counted there */}
      <Text style={c.leads ? [s.pts, s.dim, { width: 110, fontWeight: 400 }] : s.pts}>{c.leads ? `with ${c.leads}` : noPoints ? "" : `${c.points} pts`}</Text>
    </View>
  );
}

function Unit({ u, stats, first, noPoints, flag }: { u: SheetUnit; stats: StatColumn[]; first: boolean; noPoints?: boolean; flag?: string }) {
  return (
    <View style={[s.row, first ? { borderTopWidth: 0 } : {}]} wrap={false}>
      <View style={[s.cName, { flexDirection: "row" }]}>
        {/* Its regiment's flag, when it has one, in a column of its own beside the name and the rules */}
        {flag && <Image src={flag} style={{ width: 24, height: 16, marginRight: 5, alignSelf: "center" }} />}
        <View style={{ flex: 1 }}>
          <Text>
            <Text style={s.unitName}>
              {u.qty > 1 ? `${u.qty}× ` : ""}
              {u.name}
            </Text>
            {u.kind && <Text style={[s.dim, s.cell]}> · {u.kind}</Text>}
            {u.attached && <Text style={[s.dim, s.cell, { fontStyle: "italic" }]}> ({u.attached})</Text>}
          </Text>
          {u.special.length > 0 && <Text style={s.rules}>{u.special.join(", ")}</Text>}
        </View>
      </View>
      <Text style={[s.cType, s.cell]}>{u.type}</Text>
      {stats.map(({ key }) => (
        <Text key={key} style={[stats.length > 5 ? s.cStatNarrow : s.cStat, s.cell]}>
          {u.stats[key] || "—"}
        </Text>
      ))}
      {!noPoints && <Text style={[s.cPts, s.cell]}>{u.points}</Text>}
    </View>
  );
}

function Brigade({
  b,
  stats,
  images,
  ratingWords,
  noPoints,
}: {
  b: SheetBrigade;
  stats: StatColumn[];
  images: SheetImages;
  ratingWords: [string, string];
  noPoints?: boolean;
}) {
  const count = b.groups.reduce((n, g) => n + g.units.length + (g.label ? 1 : 0), 0);
  return (
    // Kept to one page where it fits; a long one breaks between units, its column heads repeated
    <View style={s.card} wrap={count > 22}>
      <View style={s.cardHead} minPresenceAhead={60}>
        <Text style={s.cardTitle}>
          {b.name}
          {b.type && <Text style={[s.dim, { fontFamily: "Garamond", fontSize: 9.5 }]}> · {b.type}</Text>}
        </Text>
        <Text style={s.dim}>{noPoints ? unitsText(b.units) : `${b.points} pts`}</Text>
      </View>
      {b.commander && (
        <Commander
          c={b.commander}
          img={b.commander.portrait && images.portraits.get(b.commander.portrait.src)}
          ratingWords={ratingWords}
          noPoints={noPoints}
        />
      )}
      {b.historical.length > 0 && (
        <Text style={s.historical}>
          <Text style={{ fontWeight: 600 }}>As it fought:</Text> {b.historical.join("; ")}
        </Text>
      )}
      {count > 0 ? (
        <>
          <View style={s.th} fixed={count > 22}>
            <Text style={[s.cName, s.thText]}>Unit</Text>
            <Text style={[s.cType, s.thText]}>Type</Text>
            {stats.map(({ key, short }) => (
              <Text key={key} style={[stats.length > 5 ? s.cStatNarrow : s.cStat, s.thText]}>
                {short}
              </Text>
            ))}
            {!noPoints && <Text style={[s.cPts, s.thText]}>Pts</Text>}
          </View>
          {b.groups.map((g, i) => (
            // A regiment's battalions under its heading, its rule carried down beside them
            <View key={i} style={g.label ? { marginTop: 7 } : {}}>
              {g.label && (
                <Text style={s.regiment} minPresenceAhead={24}>
                  {g.label}
                </Text>
              )}
              <View style={g.label ? s.regimentBlock : {}}>
                {g.units.map((u, j) => (
                  <Unit key={j} u={u} stats={stats} first={j === 0} noPoints={noPoints} flag={u.flag && images.regimentFlags.get(u.flag)} />
                ))}
              </View>
            </View>
          ))}
        </>
      ) : (
        <Text style={[s.dim, { fontStyle: "italic", marginTop: 4 }]}>No units yet</Text>
      )}
    </View>
  );
}

function Status({ sheet }: { sheet: RosterSheet }) {
  const { errors, todos, historical } = sheet.issues;
  const block = (title: string, items: string[], style: Styles[string]) =>
    items.length > 0 && (
      <View style={[s.status, style]} wrap={false}>
        <Text style={s.statusTitle}>{title}</Text>
        <Bullets items={items} />
      </View>
    );
  // Only what's out of the ordinary: a list within its limits says nothing
  return (
    <>
      {block(
        errors.length === 1 ? "1 thing to fix" : `${errors.length} things to fix`,
        errors,
        { backgroundColor: "#a62b3c", color: "#fff" }
      )}
      {block("Still to add", todos, { backgroundColor: "#f5efe6", borderLeftWidth: 3, borderLeftColor: "#c07f38" })}
      {block(
        historical.length === 1 ? "1 historical departure" : `${historical.length} historical departures`,
        historical,
        { backgroundColor: "#f1f2f4", borderLeftWidth: 3, borderLeftColor: "#4b5b7c", color: "#24304a" }
      )}
    </>
  );
}

function RosterDocument({ sheet, images }: { sheet: RosterSheet; images: SheetImages }) {
  const portrait = sheet.portrait && images.portraits.get(sheet.portrait.src);
  const rules = [
    { title: "Special rules", items: sheet.specialRules },
    { title: "Allied contingents", items: sheet.allies },
    { title: "Army notes", items: sheet.notes },
  ].filter((r) => r.items.length > 0);

  return (
    <Document title={sheet.title} subject={`${sheet.subtitle.join(" · ")} · ${sheet.size}`} creator="Army Builder">
      <Page size="A4" style={s.page}>
        <View style={s.head}>
          {portrait ? (
            <View style={s.portrait}>
              <Image src={portrait} style={s.portraitImg} />
              {images.flag && <Image src={images.flag} style={s.portraitFlag} />}
            </View>
          ) : (
            images.flag && <Image src={images.flag} style={s.flag} />
          )}
          <View style={{ flex: 1 }}>
            <Text style={s.title}>{sheet.title}</Text>
            <Text style={s.dim}>{sheet.subtitle.join(" · ")}</Text>
            {sheet.community && (
              <View style={s.community}>
                <Text style={s.communityBadge}>COMMUNITY-MADE</Text>
                <Text style={[s.dim, { fontSize: 8 }]}>
                  {sheet.community.author ? `List by ${sheet.community.author}` : "A fan-made list"}, not an official
                  Warlord Games list
                </Text>
              </View>
            )}
          </View>
          <View style={{ alignItems: "center" }}>
            <Text style={s.total}>{sheet.size}</Text>
            <Text style={[s.dim, { fontSize: 8, marginTop: 3 }]}>
              {sheet.brigadeCount} {sheet.brigadeWords[sheet.brigadeCount === 1 ? 0 : 1]}
            </Text>
          </View>
        </View>

        {sheet.origin && (
          <View style={s.origin} wrap={false}>
            <Text style={s.kicker}>
              Historical force · {sheet.origin.battle}, {sheet.origin.date}
            </Text>
            <Text style={s.originName}>
              {sheet.origin.force}
              {sheet.origin.formation && (
                <Text style={[s.dim, { fontFamily: "Garamond", fontSize: 9.5 }]}> · {sheet.origin.formation}</Text>
              )}
            </Text>
            <Text style={{ marginTop: 2 }}>{sheet.origin.summary}</Text>
          </View>
        )}

        <Status sheet={sheet} />

        {sheet.command.length > 0 && (
          <View style={[s.card, { borderTopColor: BROWN_DARK }]} wrap={false}>
            <View style={s.cardHead}>
              <Text style={s.cardTitle}>{sheet.commandTitle}</Text>
              {!sheet.noPoints && sheet.command.some((c) => !c.leads) && <Text style={s.dim}>{sheet.commandPoints} pts</Text>}
            </View>
            {sheet.command.map((c, i) => (
              <Commander
                key={i}
                c={c}
                img={c.portrait && images.portraits.get(c.portrait.src)}
                ratingWords={sheet.ratingWords}
                noPoints={sheet.noPoints}
              />
            ))}
          </View>
        )}

        {sheet.brigades.map((b) => (
          <Brigade key={b.key} b={b} stats={sheet.stats} images={images} ratingWords={sheet.ratingWords} noPoints={sheet.noPoints} />
        ))}

        {sheet.allyContingents.map((c) => (
          <View key={c.key}>
            <View style={s.alliesHead} minPresenceAhead={60}>
              <Text style={s.cardTitle}>{c.name}</Text>
              <Text style={s.dim}>{c.points} pts</Text>
            </View>
            {c.brigades.map((b) => (
              <Brigade key={b.key} b={b} stats={sheet.stats} images={images} ratingWords={sheet.ratingWords} noPoints={sheet.noPoints} />
            ))}
          </View>
        ))}

        <View style={s.foot} wrap={false}>
          <Text style={s.dim}>
            {sheet.brigadeCount} {sheet.brigadeWords[sheet.brigadeCount === 1 ? 0 : 1]}
          </Text>
          <Text style={{ fontWeight: 700, fontSize: 12 }}>{sheet.size} total</Text>
        </View>

        {rules.length > 0 && (
          <View style={s.rulesBlock}>
            {rules.map((r) => (
              <View key={r.title} style={s.rulesCol}>
                <Text style={s.rulesTitle} minPresenceAhead={30}>
                  {r.title}
                </Text>
                <Bullets items={r.items} />
              </View>
            ))}
          </View>
        )}

        <View style={s.pageFoot} fixed>
          <Text>
            {sheet.title} · {sheet.size}
          </Text>
          <Text render={({ pageNumber, totalPages }) => `${pageNumber} of ${totalPages}`} />
        </View>
      </Page>
    </Document>
  );
}

/**
 * A picture, ready to draw on a canvas. Fetched rather than loaded as an <img>: the offline worker keeps the
 * page's own copies of the portraits, which a canvas may not read back, so the PDF asks for its own.
 */
async function loadImage(src: string): Promise<HTMLImageElement> {
  const res = await fetch(src, { mode: "cors" });
  if (!res.ok) throw new Error(`${res.status} ${src}`);
  const url = URL.createObjectURL(await res.blob());
  try {
    return await new Promise((resolve, reject) => {
      const img = new window.Image();
      img.onload = () => resolve(img);
      img.onerror = reject;
      img.src = url;
    });
  } finally {
    // Drawn straight away, so the object URL can go once the picture has loaded
    setTimeout(() => URL.revokeObjectURL(url), 0);
  }
}

/** Where object-fit: cover with this focus ("50% 20%") takes the source rectangle from */
function coverSource(img: HTMLImageElement, w: number, h: number, focus = "50% 50%") {
  const [fx, fy] = focus.split(" ").map((p) => parseFloat(p) / 100);
  const scale = Math.max(w / img.naturalWidth, h / img.naturalHeight);
  const sw = w / scale;
  const sh = h / scale;
  return { sx: (img.naturalWidth - sw) * (fx ?? 0.5), sy: (img.naturalHeight - sh) * (fy ?? 0.5), sw, sh };
}

/** A portrait cut round, with the gold rim the site gives them; a coat of arms whole, as it is on the site */
async function roundPortrait(art: HistoricalArt): Promise<string> {
  const img = await loadImage(art.src);
  const size = 240;
  const canvas = document.createElement("canvas");
  canvas.width = canvas.height = size;
  const ctx = canvas.getContext("2d")!;
  // A coat of arms is drawn whole, its shield's own shape, as on the site
  if (art.arms) {
    const scale = Math.min(size / img.naturalWidth, size / img.naturalHeight);
    const w = img.naturalWidth * scale;
    const h = img.naturalHeight * scale;
    ctx.drawImage(img, (size - w) / 2, (size - h) / 2, w, h);
    return canvas.toDataURL("image/png");
  }
  const { sx, sy, sw, sh } = coverSource(img, size, size, art.focus ?? "50% 20%");
  ctx.save();
  ctx.beginPath();
  ctx.arc(size / 2, size / 2, size / 2 - 1, 0, Math.PI * 2);
  ctx.clip();
  ctx.drawImage(img, sx, sy, sw, sh, 0, 0, size, size);
  ctx.restore();
  ctx.beginPath();
  ctx.arc(size / 2, size / 2, size / 2 - 5, 0, Math.PI * 2);
  ctx.lineWidth = 9;
  ctx.strokeStyle = "#d9c287";
  ctx.stroke();
  return canvas.toDataURL("image/png");
}

/** A flag (often an SVG, which the PDF can't take) as a PNG, cropped to 3:2 with a cream edge */
async function flagPng(src: string, edge: boolean): Promise<string> {
  const img = await loadImage(src);
  const w = 180;
  const h = 120;
  const canvas = document.createElement("canvas");
  canvas.width = w;
  canvas.height = h;
  const ctx = canvas.getContext("2d")!;
  const nw = img.naturalWidth || w;
  const nh = img.naturalHeight || h;
  const scale = Math.max(w / nw, h / nh);
  ctx.drawImage(img, (w - nw * scale) / 2, (h - nh * scale) / 2, nw * scale, nh * scale);
  if (edge) {
    ctx.lineWidth = 10;
    ctx.strokeStyle = "#fbf6e9";
    ctx.strokeRect(0, 0, w, h);
  }
  return canvas.toDataURL("image/png");
}

async function sheetImages(sheet: RosterSheet): Promise<SheetImages> {
  const arts = [
    sheet.portrait,
    ...sheet.command.map((c) => c.portrait),
    ...[...sheet.brigades, ...sheet.allyContingents.flatMap((c) => c.brigades)].map((b) => b.commander?.portrait),
  ]
    .filter((a): a is HistoricalArt => !!a)
    .filter((a, i, all) => all.findIndex((b) => b.src === a.src) === i);
  const portraits = new Map<string, string>();
  // A picture that won't load (offline, say) is left out rather than stopping the PDF
  await Promise.all(
    arts.map((a) =>
      roundPortrait(a)
        .then((png) => portraits.set(a.src, png))
        .catch(() => {})
    )
  );
  const flag = sheet.flag ? await flagPng(sheet.flag, !!sheet.portrait).catch(() => undefined) : undefined;
  const regimentFlags = new Map<string, string>();
  const srcs = new Set(
    [...sheet.brigades, ...sheet.allyContingents.flatMap((c) => c.brigades)].flatMap((b) =>
      b.groups.flatMap((g) => g.units.map((u) => u.flag)).filter((f): f is string => !!f)
    )
  );
  await Promise.all(
    [...srcs].map((src) =>
      flagPng(src, false)
        .then((png) => regimentFlags.set(src, png))
        .catch(() => {})
    )
  );
  return { flag, portraits, regimentFlags };
}

/** The roster as a PDF file */
export async function rosterPdfBlob(sheet: RosterSheet): Promise<Blob> {
  const images = await sheetImages(sheet);
  return pdf(<RosterDocument sheet={sheet} images={images} />).toBlob();
}
