"""
bulk-data-collection.py
Collect all posts from a Threads user with cursor-based pagination and export to CSV.

Usage:
    THREDLY_API_KEY=your-key python bulk-data-collection.py [username]
"""

import csv
import os
import sys
import time
import requests

API_KEY = os.environ.get("THREDLY_API_KEY")
BASE_URL = "https://thredly.dev/api"

if not API_KEY:
    print("Error: THREDLY_API_KEY environment variable is not set.")
    sys.exit(1)

HEADERS = {"x-api-key": API_KEY}


def get_user_id(username: str) -> str:
    """Resolve username to userId."""
    response = requests.get(
        f"{BASE_URL}/user/info",
        params={"username": username},
        headers=HEADERS,
        timeout=30,
    )
    response.raise_for_status()
    return response.json()["data"]["userId"]


def fetch_posts_page(user_id: str, cursor: str | None = None) -> dict:
    """Fetch one page of posts, optionally with a cursor."""
    params = {}
    if cursor:
        params["cursor"] = cursor

    response = requests.get(
        f"{BASE_URL}/user/{user_id}/posts",
        params=params,
        headers=HEADERS,
        timeout=30,
    )
    response.raise_for_status()
    return response.json()


def collect_all_posts(username: str) -> list[dict]:
    """Paginate through all posts and collect them."""
    user_id = get_user_id(username)
    print(f"Collecting posts for @{username} (userId: {user_id})...\n")

    all_posts = []
    cursor = None
    page = 1

    while True:
        print(f"  Fetching page {page}...", end="", flush=True)
        result = fetch_posts_page(user_id, cursor)

        posts = result.get("data", [])
        all_posts.extend(posts)
        print(f" {len(posts)} posts (total: {len(all_posts)})")

        cursor = result.get("nextCursor")
        if not cursor:
            break

        page += 1
        time.sleep(0.2)  # Respect rate limits

    return all_posts


def export_to_csv(posts: list[dict], filename: str) -> None:
    """Export posts list to a CSV file."""
    if not posts:
        print("No posts to export.")
        return

    fieldnames = ["id", "text", "likeCount", "replyCount", "repostCount", "createdAt"]

    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(posts)

    print(f"\nExported {len(posts)} posts to {filename}")


def print_summary(posts: list[dict]) -> None:
    """Print basic stats about collected posts."""
    if not posts:
        return

    total_likes = sum(p.get("likeCount", 0) for p in posts)
    total_replies = sum(p.get("replyCount", 0) for p in posts)
    total_reposts = sum(p.get("repostCount", 0) for p in posts)

    print("\n--- Collection Summary ---")
    print(f"Total posts:    {len(posts):,}")
    print(f"Total likes:    {total_likes:,}")
    print(f"Total replies:  {total_replies:,}")
    print(f"Total reposts:  {total_reposts:,}")
    print(f"Avg likes/post: {total_likes / len(posts):.1f}")


def main() -> None:
    username = sys.argv[1] if len(sys.argv) > 1 else "zuck"
    output_file = f"{username}_posts.csv"

    try:
        posts = collect_all_posts(username)
        print_summary(posts)
        export_to_csv(posts, output_file)

    except requests.HTTPError as e:
        print(f"HTTP Error: {e.response.status_code} — {e.response.text}")
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
