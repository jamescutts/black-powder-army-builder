// Copies every commander portrait the battles show (src/data/battles/*.json, a force's or a side's
// "portrait") into public/portraits and points its "src" at the copy, so the site serves them itself
// rather than hot-linking Wikimedia. The "page" link, which credits the picture, is left as it is.
// Run it after adding a battle or a portrait; portraits already served from /portraits are skipped.
//
//   npm run localise:portraits
import { existsSync, mkdirSync, readdirSync, readFileSync, writeFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import path from "node:path";

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const battlesDir = path.join(root, "src/data/battles");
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

async function download(src, dest) {
  for (let attempt = 1; ; attempt++) {
    const res = await fetch(src, { headers });
    if (res.ok) {
      writeFileSync(dest, Buffer.from(await res.arrayBuffer()));
      return;
    }
    if (attempt >= 4 || (res.status !== 429 && res.status < 500)) throw new Error(`${res.status} for ${src}`);
    await new Promise((r) => setTimeout(r, 2000 * attempt));
  }
}

let copied = 0;
let failed = 0;
for (const file of readdirSync(battlesDir).filter((f) => f.endsWith(".json"))) {
  const full = path.join(battlesDir, file);
  const text = readFileSync(full, "utf8");
  // Rewrite each remote portrait src in place, leaving the rest of the file's formatting alone
  const srcs = [...text.matchAll(/"portrait":\s*\{[^{}]*?"src":\s*"(https?:\/\/[^"]+)"/g)].map((m) => m[1]);
  if (!srcs.length) continue;
  let out = text;
  for (const src of new Set(srcs)) {
    const name = fileName(src);
    const dest = path.join(outDir, name);
    try {
      if (!existsSync(dest)) {
        await download(src, dest);
        copied++;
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
