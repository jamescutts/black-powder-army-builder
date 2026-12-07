/**
 * Each private preview (lib/preview.ts) by id, with the SHA-256 of the code that unlocks it, not the code itself, so
 * reading the site's source doesn't give it away. Shared by the browser and the server: the server only keeps an
 * unlocked preview in an account when it's one of these (app/api/sync).
 */
export const PREVIEWS: Record<string, string> = {
  // Tim Richardson's Blood in the Sands, and the campaign in Egypt and Syria built from it
  "blood-in-the-sands": "3c102e92bfed16bf3d3ea82eba91315e6f20ee970eb1c5e02f301be4e482e443",
  // Black Powder Epic Battles: Revolution!, transcribed from a review video until it's checked against the book
  "epic-battles-revolution": "03b8ac57ecf6f3c61c5a86ce3c724122c17cd7703aee92ee0c4a4f5586193684",
};

/** Whether this is one of the site's previews */
export const isPreviewId = (id: string) => Object.hasOwn(PREVIEWS, id);
