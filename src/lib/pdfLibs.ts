// The PDF export, loaded only when someone first exports: the PDF library and the roster's layout for it
// (components/RosterPdf), and the fonts it sets the roster in. Kept in one place so the export and the offline
// warm-up (OfflineSupport) load the very same files, which the service worker then has saved for when there's
// no connection.
const PDF_FONTS = [
  "EBGaramond-400",
  "EBGaramond-400-italic",
  "EBGaramond-600",
  "EBGaramond-600-italic",
  "EBGaramond-700",
  "Spectral-600",
].map((name) => `/fonts/pdf/${name}.woff`);

export async function loadPdfLibs() {
  const [mod] = await Promise.all([
    import("@/components/RosterPdf"),
    ...PDF_FONTS.map((url) => fetch(url).then((r) => r.arrayBuffer())),
  ]);
  return { rosterPdfBlob: mod.rosterPdfBlob };
}
