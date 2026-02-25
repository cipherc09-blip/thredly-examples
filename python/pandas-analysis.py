"""
pandas-analysis.py
Fetch Threads posts and perform basic engagement analysis with pandas.

Usage:
    THREDLY_API_KEY=your-key python pandas-analysis.py [username]
"""

import os
import sys
import time
import requests
import pandas as pd

API_KEY = os.environ.get("THREDLY_API_KEY")
BASE_URL = "https://thredly.dev/api"

if not API_KEY:
    print("Error: THREDLY_API_KEY environment variable is not set.")
    sys.exit(1)

HEADERS = {"x-api-key": API_KEY}


def get_user_id(username: str) -> str:
    response = requests.get(
        f"{BASE_URL}/user/info",
        params={"username": username},
        headers=HEADERS,
        timeout=30,
    )
    response.raise_for_status()
    return response.json()["data"]["userId"]


def collect_posts(username: str, max_pages: int = 5) -> list[dict]:
    """Collect up to max_pages of posts for analysis."""
    user_id = get_user_id(username)
    print(f"Fetching posts for @{username}...\n")

    all_posts: list[dict] = []
    cursor = None

    for page in range(1, max_pages + 1):
        params = {"cursor": cursor} if cursor else {}
        response = requests.get(
            f"{BASE_URL}/user/{user_id}/posts",
            params=params,
            headers=HEADERS,
            timeout=30,
        )
        response.raise_for_status()
        result = response.json()

        posts = result.get("data", [])
        all_posts.extend(posts)
        print(f"  Page {page}: {len(posts)} posts")

        cursor = result.get("nextCursor")
        if not cursor:
            break

        time.sleep(0.2)

    return all_posts


def analyze(df: pd.DataFrame) -> None:
    """Run and print basic engagement analysis."""
    print("\n--- DataFrame Info ---")
    print(f"Shape: {df.shape[0]} rows x {df.shape[1]} columns")
    print(f"Columns: {list(df.columns)}\n")

    numeric_cols = ["likeCount", "replyCount", "repostCount"]
    existing = [c for c in numeric_cols if c in df.columns]

    if existing:
        print("--- Engagement Statistics ---")
        print(df[existing].describe().to_string())

        print("\n--- Top 5 Posts by Likes ---")
        top = df.nlargest(5, "likeCount")[["text", "likeCount", "replyCount"]].copy()
        top["text"] = top["text"].str.slice(0, 80) + "..."
        print(top.to_string(index=False))

        # Engagement rate: (likes + replies + reposts) / total posts
        df["engagement"] = df[existing].sum(axis=1)
        print(f"\nMean engagement per post: {df['engagement'].mean():.1f}")
        print(f"Median engagement:        {df['engagement'].median():.1f}")
        print(f"Max engagement:           {df['engagement'].max():,}")

    if "createdAt" in df.columns:
        df["createdAt"] = pd.to_datetime(df["createdAt"], errors="coerce")
        if df["createdAt"].notna().any():
            print(f"\nDate range: {df['createdAt'].min().date()} to {df['createdAt'].max().date()}")


def main() -> None:
    username = sys.argv[1] if len(sys.argv) > 1 else "zuck"

    try:
        posts = collect_posts(username)

        if not posts:
            print("No posts found.")
            return

        df = pd.DataFrame(posts)
        analyze(df)

        # Optional: save to CSV
        output = f"{username}_analysis.csv"
        df.to_csv(output, index=False)
        print(f"\nSaved DataFrame to {output}")

    except requests.HTTPError as e:
        print(f"HTTP Error: {e.response.status_code} — {e.response.text}")
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
