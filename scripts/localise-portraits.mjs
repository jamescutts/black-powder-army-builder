// Copies every commander portrait the site shows (any "portrait" in the JSON under src/data: a force's,
// a side's, or a general's in general-portraits.json) into public/portraits and points its "src" at the copy, so the site serves them itself
// rather than hot-linking Wikimedia. The "page" link, which credits the picture, is left as it is.
// Run it after adding a battle or a portrait; portraits already served from /portraits are skipped.
//
//   npm run localise:portraits
import { existsSync, mkdirSync, readdirSync, readFileSync, renameSync, writeFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import path from "node:path";

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const dataDir = path.join(root, "src/data");
const outDir = path.join(root, "public/portraits");
mkdirSync(outDir, { recursive: true });

// Wikimedia turns away requests without a descriptive User-Agent
const headers = { "User-Agent": "black-powder-army-builder portrait copier (Node fetch)" };

/** The Commons file's name, made safe for a path: Pierre_Joseph_Habert.JPG -> pierre-joseph-habert.jpg */
function fileName(src) {
  const url = new URL(src);
  const parts = url.pathname.split("/");
  // A thumbnail's path ends .../<file>/<width>px-<file>; take the width so two sizes don't collide
  const thumb = parts.includes("thumb");
  const original = decodeURIComponent(thumb ? parts.at(-2) : parts.at(-1));
  const width = thumb ? parts.at(-1).match(/^(\d+)px-/)?.[1] : null;
  const ext = path.extname(original).toLowerCase().replace(".jpeg", ".jpg");
  // A thumbnail of a non-raster original (tif, svg, pdf) is served as jpg or png
  const servedExt = thumb ? path.extname(parts.at(-1)).toLowerCase().replace(".jpeg", ".jpg") : ext;
  const stem = path
    .basename(original, path.extname(original))
    .normalize("NFKD")
    .replace(/[̀-ͯ]/g, "")
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, "-")
    .replace(/^-|-$/g, "");
  return `${stem}${width ? `-${width}` : ""}${servedExt}`;
}

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

/** A 250px thumbnail's address for a full-size Commons original, which is smaller and throttled less */
function thumbOf(src) {
  const m = src.match(/^(https:\/\/upload\.wikimedia\.org\/wikipedia\/commons)\/(\w\/\w\w)\/([^/]+)$/);
  if (!m) return null;
  const ext = path.extname(m[3]).toLowerCase();
  const served = [".jpg", ".jpeg", ".png", ".gif"].includes(ext) ? "" : ".jpg";
  return `${m[1]}/thumb/${m[2]}/${m[3]}/250px-${m[3]}${served}`;
}

async function fetchOk(src) {
  for (let attempt = 1; ; attempt++) {
    const res = await fetch(src, { headers });
    if (res.ok) return Buffer.from(await res.arrayBuffer());
    if (attempt >= 6 || (res.status !== 429 && res.status < 500)) throw new Error(`${res.status} for ${src}`);
    // Wikimedia says how long to wait when it's throttling; otherwise back off
    const retry = Number(res.headers.get("retry-after"));
    await sleep(retry > 0 ? retry * 1000 : 5000 * attempt);
  }
}

/** Writes a file whole or not at all, so a failed run leaves nothing half-written to be skipped next time */
function save(dest, bytes) {
  writeFileSync(dest + ".part", bytes);
  renameSync(dest + ".part", dest);
}

/** Downloads a portrait, as a 250px thumbnail where it's a larger original; returns the name it's saved as */
async function download(src, name) {
  const thumb = thumbOf(src);
  if (thumb) {
    try {
      const thumbName = fileName(thumb);
      const dest = path.join(outDir, thumbName);
      if (!existsSync(dest)) save(dest, await fetchOk(thumb));
      return thumbName;
    } catch {
      // An original narrower than 250px has no such thumbnail: take the original
    }
  }
  const dest = path.join(outDir, name);
  if (!existsSync(dest)) save(dest, await fetchOk(src));
  return name;
}

/** Every JSON file under a folder */
function jsonFiles(dir) {
  return readdirSync(dir, { withFileTypes: true }).flatMap((e) =>
    e.isDirectory() ? jsonFiles(path.join(dir, e.name)) : e.name.endsWith(".json") ? [path.join(dir, e.name)] : []
  );
}

let copied = 0;
let failed = 0;
for (const full of jsonFiles(dataDir)) {
  const file = path.relative(dataDir, full);
  const text = readFileSync(full, "utf8");
  // Rewrite each remote portrait src in place, leaving the rest of the file's formatting alone
  const srcs = [...text.matchAll(/"portrait":\s*\{[^{}]*?"src":\s*"(https?:\/\/[^"]+)"/g)].map((m) => m[1]);
  if (!srcs.length) continue;
  let out = text;
  for (const src of new Set(srcs)) {
    try {
      const before = readdirSync(outDir).length;
      const name = await download(src, fileName(src));
      if (readdirSync(outDir).length > before) {
        copied++;
        await sleep(300);
      }
      out = out.split(`"${src}"`).join(`"/portraits/${name}"`);
    } catch (e) {
      failed++;
      console.error(`${file}: ${e.message}`);
    }
  }
  if (out !== text) {
    writeFileSync(full, out);
    console.log(`${file}: ${new Set(srcs).size} portrait(s)`);
  }
}
console.log(`Copied ${copied} new portrait(s) into public/portraits${failed ? `; ${failed} failed` : ""}`);
if (failed) process.exitCode = 1;
