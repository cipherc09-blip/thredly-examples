/**
 * basic-user-profile.ts
 * Fetch a Threads user profile by username using the thredly API.
 *
 * Usage:
 *   THREDLY_API_KEY=your-key npx ts-node basic-user-profile.ts
 */

const API_KEY = process.env.THREDLY_API_KEY;
const BASE_URL = "https://thredly.dev/api";

if (!API_KEY) {
  console.error("Error: THREDLY_API_KEY environment variable is not set.");
  process.exit(1);
}

interface UserInfo {
  userId: string;
  username: string;
  fullName: string;
}

interface UserProfile {
  userId: string;
  username: string;
  fullName: string;
  biography: string;
  followerCount: number;
  followingCount: number;
  postCount: number;
  isVerified: boolean;
  profilePicUrl: string;
}

async function getUserInfo(username: string): Promise<UserInfo> {
  const response = await fetch(`${BASE_URL}/user/info?username=${username}`, {
    headers: { "x-api-key": API_KEY! },
  });

  if (!response.ok) {
    throw new Error(`Failed to get user info: ${response.status} ${response.statusText}`);
  }

  const data = await response.json() as { data: UserInfo };
  return data.data;
}

async function getUserProfile(userId: string): Promise<UserProfile> {
  const response = await fetch(`${BASE_URL}/user/${userId}`, {
    headers: { "x-api-key": API_KEY! },
  });

  if (!response.ok) {
    throw new Error(`Failed to get user profile: ${response.status} ${response.statusText}`);
  }

  const data = await response.json() as { data: UserProfile };
  return data.data;
}

async function main(): Promise<void> {
  const username = process.argv[2] ?? "zuck";

  console.log(`Fetching profile for: @${username}\n`);

  try {
    // Step 1: Resolve username to userId
    const userInfo = await getUserInfo(username);
    console.log(`Resolved userId: ${userInfo.userId}`);

    // Step 2: Fetch full profile using userId
    const profile = await getUserProfile(userInfo.userId);

    console.log("\n--- User Profile ---");
    console.log(`Username:   @${profile.username}`);
    console.log(`Full Name:  ${profile.fullName}`);
    console.log(`Bio:        ${profile.biography}`);
    console.log(`Followers:  ${profile.followerCount.toLocaleString()}`);
    console.log(`Following:  ${profile.followingCount.toLocaleString()}`);
    console.log(`Posts:      ${profile.postCount.toLocaleString()}`);
    console.log(`Verified:   ${profile.isVerified ? "Yes" : "No"}`);
  } catch (error) {
    console.error("Error:", error instanceof Error ? error.message : error);
    process.exit(1);
  }
}

main();
