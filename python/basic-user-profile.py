"""
basic-user-profile.py
Fetch a Threads user profile by username using the thredly API.

Usage:
    THREDLY_API_KEY=your-key python basic-user-profile.py [username]
"""

import os
import sys
import requests

API_KEY = os.environ.get("THREDLY_API_KEY")
BASE_URL = "https://thredly.dev/api"

if not API_KEY:
    print("Error: THREDLY_API_KEY environment variable is not set.")
    sys.exit(1)

HEADERS = {"x-api-key": API_KEY}


def get_user_info(username: str) -> dict:
    """Resolve a username to userId and basic info."""
    response = requests.get(
        f"{BASE_URL}/user/info",
        params={"username": username},
        headers=HEADERS,
        timeout=30,
    )
    response.raise_for_status()
    return response.json()["data"]


def get_user_profile(user_id: str) -> dict:
    """Fetch full profile for a userId."""
    response = requests.get(
        f"{BASE_URL}/user/{user_id}",
        headers=HEADERS,
        timeout=30,
    )
    response.raise_for_status()
    return response.json()["data"]


def main() -> None:
    username = sys.argv[1] if len(sys.argv) > 1 else "zuck"
    print(f"Fetching profile for: @{username}\n")

    try:
        # Step 1: Resolve username to userId
        user_info = get_user_info(username)
        user_id = user_info["userId"]
        print(f"Resolved userId: {user_id}")

        # Step 2: Fetch full profile
        profile = get_user_profile(user_id)

        print("\n--- User Profile ---")
        print(f"Username:   @{profile.get('username', '')}")
        print(f"Full Name:  {profile.get('fullName', '')}")
        print(f"Bio:        {profile.get('biography', '')}")
        print(f"Followers:  {profile.get('followerCount', 0):,}")
        print(f"Following:  {profile.get('followingCount', 0):,}")
        print(f"Posts:      {profile.get('postCount', 0):,}")
        print(f"Verified:   {'Yes' if profile.get('isVerified') else 'No'}")

    except requests.HTTPError as e:
        print(f"HTTP Error: {e.response.status_code} — {e.response.text}")
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
