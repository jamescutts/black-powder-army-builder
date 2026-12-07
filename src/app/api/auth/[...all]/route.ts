import { getAuth } from "@/lib/auth";

// Every response depends on who's asking (their session cookie), so none is ever cached or prerendered
export const dynamic = "force-dynamic";

// Better Auth's endpoints: sending sign-in links, following them, the session and signing out
async function handle(request: Request) {
  const auth = await getAuth(request);
  return auth.handler(request);
}

export const GET = handle;
export const POST = handle;
