/**
 * search-threads.ts
 * Search Threads for posts and profiles using the thredly API.
 *
 * Usage:
 *   THREDLY_API_KEY=your-key npx ts-node search-threads.ts [query]
 */

const API_KEY = process.env.THREDLY_API_KEY;
const BASE_URL = "https://thredly.dev/api";

if (!API_KEY) {
  console.error("Error: THREDLY_API_KEY environment variable is not set.");
  process.exit(1);
}

type SearchMode = "top" | "recent" | "profiles";

interface SearchPost {
  id: string;
  text: string;
  likeCount: number;
  username: string;
}

interface SearchProfile {
  userId: string;
  username: string;
  fullName: string;
  followerCount: number;
}

interface SearchResponse {
  data: (SearchPost | SearchProfile)[];
  mode: SearchMode;
}

async function search(query: string, mode: SearchMode): Promise<SearchResponse> {
  const url = new URL(`${BASE_URL}/search/${mode}`);
  url.searchParams.set("q", query);

  const response = await fetch(url.toString(), {
    headers: { "x-api-key": API_KEY! },
  });

  if (!response.ok) {
    throw new Error(`Search failed (${mode}): ${response.status} ${response.statusText}`);
  }

  const data = await response.json() as { data: (SearchPost | SearchProfile)[] };
  return { data: data.data, mode };
}

function printSearchResults(results: SearchResponse): void {
  console.log(`\n=== ${results.mode.toUpperCase()} (${results.data.length} results) ===`);

  if (results.data.length === 0) {
    console.log("  (no results)");
    return;
  }

  results.data.slice(0, 5).forEach((item, i) => {
    if (results.mode === "profiles") {
      const profile = item as SearchProfile;
      console.log(`  ${i + 1}. @${profile.username} — ${profile.fullName} (${(profile.followerCount ?? 0).toLocaleString()} followers)`);
    } else {
      const post = item as SearchPost;
      const text = post.text?.slice(0, 100) ?? "(no text)";
      console.log(`  ${i + 1}. @${post.username}: ${text}...`);
      console.log(`     Likes: ${post.likeCount ?? 0}`);
    }
  });

  if (results.data.length > 5) {
    console.log(`  ... and ${results.data.length - 5} more`);
  }
}

async function main(): Promise<void> {
  const query = process.argv.slice(2).join(" ") || "threads api";

  console.log(`Searching Threads for: "${query}"\n`);

  try {
    const modes: SearchMode[] = ["top", "recent", "profiles"];

    // Run all three search modes in parallel
    const results = await Promise.all(modes.map((mode) => search(query, mode)));

    results.forEach(printSearchResults);
  } catch (error) {
    console.error("Error:", error instanceof Error ? error.message : error);
    process.exit(1);
  }
}

main();
