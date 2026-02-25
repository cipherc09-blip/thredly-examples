/**
 * fetch-user-posts.ts
 * Collect all posts from a Threads user using cursor-based pagination.
 *
 * Usage:
 *   THREDLY_API_KEY=your-key npx ts-node fetch-user-posts.ts [username]
 */

const API_KEY = process.env.THREDLY_API_KEY;
const BASE_URL = "https://thredly.dev/api";

if (!API_KEY) {
  console.error("Error: THREDLY_API_KEY environment variable is not set.");
  process.exit(1);
}

interface Post {
  id: string;
  text: string;
  likeCount: number;
  replyCount: number;
  repostCount: number;
  createdAt: string;
}

interface PostsResponse {
  data: Post[];
  nextCursor: string | null;
}

async function getUserId(username: string): Promise<string> {
  const response = await fetch(`${BASE_URL}/user/info?username=${username}`, {
    headers: { "x-api-key": API_KEY! },
  });

  if (!response.ok) {
    throw new Error(`Failed to resolve username: ${response.status}`);
  }

  const data = await response.json() as { data: { userId: string } };
  return data.data.userId;
}

async function fetchPostsPage(userId: string, cursor?: string): Promise<PostsResponse> {
  const url = new URL(`${BASE_URL}/user/${userId}/posts`);
  if (cursor) url.searchParams.set("cursor", cursor);

  const response = await fetch(url.toString(), {
    headers: { "x-api-key": API_KEY! },
  });

  if (!response.ok) {
    throw new Error(`Failed to fetch posts: ${response.status}`);
  }

  return await response.json() as PostsResponse;
}

async function fetchAllPosts(username: string): Promise<Post[]> {
  const userId = await getUserId(username);
  console.log(`Fetching posts for @${username} (userId: ${userId})...\n`);

  const allPosts: Post[] = [];
  let cursor: string | undefined;
  let page = 1;

  while (true) {
    process.stdout.write(`  Fetching page ${page}...`);
    const result = await fetchPostsPage(userId, cursor);

    allPosts.push(...result.data);
    console.log(` ${result.data.length} posts (total: ${allPosts.length})`);

    if (!result.nextCursor) break;

    cursor = result.nextCursor;
    page++;

    // Respect rate limits
    await new Promise((resolve) => setTimeout(resolve, 200));
  }

  return allPosts;
}

async function main(): Promise<void> {
  const username = process.argv[2] ?? "zuck";

  try {
    const posts = await fetchAllPosts(username);

    console.log("\n--- Summary ---");
    console.log(`Total posts collected: ${posts.length}`);

    if (posts.length > 0) {
      const totalLikes = posts.reduce((sum, p) => sum + (p.likeCount ?? 0), 0);
      const totalReplies = posts.reduce((sum, p) => sum + (p.replyCount ?? 0), 0);
      console.log(`Total likes:          ${totalLikes.toLocaleString()}`);
      console.log(`Total replies:        ${totalReplies.toLocaleString()}`);
      console.log(`Avg likes/post:       ${(totalLikes / posts.length).toFixed(1)}`);

      console.log("\n--- Latest Post ---");
      const latest = posts[0];
      if (latest) {
        console.log(`Text: ${latest.text?.slice(0, 120) ?? "(no text)"}...`);
        console.log(`Likes: ${latest.likeCount} | Replies: ${latest.replyCount}`);
      }
    }
  } catch (error) {
    console.error("Error:", error instanceof Error ? error.message : error);
    process.exit(1);
  }
}

main();
