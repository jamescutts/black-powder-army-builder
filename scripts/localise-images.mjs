// Copies every Wikimedia Commons image the site shows into public/ and points the source at the copy,
// so the site serves its pictures itself rather than hot-linking Wikimedia: commanders' portraits into
// public/portraits, paintings (battle, campaign and home page art) into public/art, and the battle maps
// in src/data/battles/plans.ts, whole so the viewer can zoom into them, into public/plans. It looks through
// every .json, .ts and .tsx file under src. The Commons "page" links, which credit each picture, are
// left as they are. Run it after adding a battle, portrait or painting; images already copied are
// skipped, so it's safe to rerun.
//
//   npm run localise:images
import { existsSync, mkdirSync, readdirSync, readFileSync, renameSync, writeFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import path from "node:path";

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const srcDir = path.join(root, "src");
const publicDir = path.join(root, "public");

// Wikimedia turns away requests without a descriptive User-Agent
const headers = { "User-Agent": "black-powder-army-builder image copier (Node fetch)" };

/** Widths to take of a full-size original: a portrait shows small, a painting as a card or banner; a
 *  battle map is kept whole */
const WIDTH = { portraits: 250, art: 960 };

const IMAGE = /https:\/\/(?:upload|thumb)\.wikimedia\.org\/wikipedia\/commons\/[^"'\s`]+/g;

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

/** The Commons file's name, made safe for a path: Pierre_Joseph_Habert.JPG -> pierre-joseph-habert.jpg */
function fileName(src) {
  const parts = new URL(src).pathname.split("/");
  // A thumbnail's path ends .../<file>/<width>px-<file>; take the width so two sizes don't collide
  const thumb = parts.includes("thumb");
  const original = decodeURIComponent(thumb ? parts.at(-2) : parts.at(-1));
  const width = thumb ? parts.at(-1).match(/^(\d+)px-/)?.[1] : null;
  // A thumbnail of a non-raster original (tif, svg, pdf) is served as jpg or png
  const ext = path.extname(thumb ? parts.at(-1) : original).toLowerCase().replace(".jpeg", ".jpg");
  const stem = path
    .basename(original, path.extname(original))
    .normalize("NFKD")
    .replace(/[̀-ͯ]/g, "")
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, "-")
    .replace(/^-|-$/g, "");
  return `${stem}${width ? `-${width}` : ""}${ext}`;
}

/** A thumbnail's address for a full-size Commons original, which is smaller and throttled less */
function thumbOf(src, width) {
  const m = src.match(/^https:\/\/(?:upload|thumb)\.wikimedia\.org\/wikipedia\/commons\/(\w\/\w\w)\/([^/]+)$/);
  if (!m) return null;
  const served = [".jpg", ".jpeg", ".png", ".gif"].includes(path.extname(m[2]).toLowerCase()) ? "" : ".jpg";
  return `https://upload.wikimedia.org/wikipedia/commons/thumb/${m[1]}/${m[2]}/${width}px-${m[2]}${served}`;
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

let copied = 0;

/** Copies an image into public/<folder>, returning its path on the site */
async function copy(src, folder) {
  mkdirSync(path.join(publicDir, folder), { recursive: true });
  const tryFetch = async (url) => {
    const name = fileName(url);
    const dest = path.join(publicDir, folder, name);
    if (!existsSync(dest)) {
      save(dest, await fetchOk(url));
      copied++;
      await sleep(300);
    }
    return `/${folder}/${name}`;
  };
  const thumb = WIDTH[folder] && thumbOf(src, WIDTH[folder]);
  if (thumb) {
    try {
      return await tryFetch(thumb);
    } catch {
      // An original narrower than the width has no such thumbnail: take the original
    }
  }
  return tryFetch(src);
}

/** A battle map if it's in plans.ts; a portrait if it's in a portraits file, under a "portrait" key, or a thumbnail no wider than 400px */
function folderFor(file, text, index, src) {
  if (file.endsWith(path.join("battles", "plans.ts"))) return "plans";
  if (/portraits\.json$/.test(file)) return "portraits";
  if (/"?portrait"?\s*:\s*\{[^{}]*$/.test(text.slice(Math.max(0, index - 400), index))) return "portraits";
  const width = Number(src.match(/\/(\d+)px-[^/]+$/)?.[1]);
  return width && width <= 400 ? "portraits" : "art";
}

function sourceFiles(dir) {
  return readdirSync(dir, { withFileTypes: true }).flatMap((e) =>
    e.isDirectory()
      ? sourceFiles(path.join(dir, e.name))
      : /\.(json|tsx?)$/.test(e.name)
        ? [path.join(dir, e.name)]
        : []
  );
}

let failed = 0;
for (const full of sourceFiles(srcDir)) {
  const file = path.relative(root, full);
  const text = readFileSync(full, "utf8");
  const found = [...text.matchAll(IMAGE)];
  if (!found.length) continue;
  const local = new Map();
  for (const m of found) {
    if (local.has(m[0])) continue;
    try {
      local.set(m[0], await copy(m[0], folderFor(file, text, m.index, m[0])));
    } catch (e) {
      failed++;
      console.error(`${file}: ${e.message}`);
    }
  }
  const out = text.replace(IMAGE, (src) => local.get(src) ?? src);
  if (out !== text) {
    writeFileSync(full, out);
    console.log(`${file}: ${local.size} image(s)`);
  }
}
console.log(`Copied ${copied} new image(s) into public${failed ? `; ${failed} failed` : ""}`);
if (failed) process.exitCode = 1;
