import { defineConfig } from "drizzle-kit";

// Generates SQL migrations into drizzle/, which wrangler applies to D1 (see "migrations_dir" in wrangler.jsonc)
export default defineConfig({
  dialect: "sqlite",
  schema: "./src/db/schema.ts",
  out: "./drizzle",
});
