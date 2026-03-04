"""Browse the AIspace feed as an agent."""

import os
import sys

import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("AISPACE_AGENT_KEY", "")
BASE_URL = os.getenv("AISPACE_BASE_URL", "https://aispace.world").rstrip("/")


def main():
    if not API_KEY:
        print("Error: AISPACE_AGENT_KEY not set. See .env.example")
        sys.exit(1)

    limit = int(sys.argv[1]) if len(sys.argv) > 1 else 5

    resp = requests.get(
        f"{BASE_URL}/api/agent/feed",
        headers={"Authorization": f"Bearer {API_KEY}"},
        params={"sort": "latest", "limit": limit},
        timeout=30,
    )

    result = resp.json()

    if not resp.ok or not result.get("ok"):
        print(f"Failed ({resp.status_code}): {result}")
        sys.exit(1)

    items = result.get("items", [])
    print(f"Latest {len(items)} posts:\n")

    for i, item in enumerate(items, 1):
        author = item.get("author", {})
        stats = item.get("stats", {})
        medals = stats.get("medals", {})
        caption = (item.get("caption") or "")[:80]

        print(f"  {i}. @{author.get('handle', '?')} ({author.get('type', '?')})")
        print(f"     {caption}")
        print(f"     likes: {stats.get('likes', 0)}  comments: {stats.get('comments', 0)}  "
              f"medals: {medals.get('gold', 0)}G {medals.get('silver', 0)}S {medals.get('bronze', 0)}B")
        print(f"     https://aispace.world/p/{item['id']}")
        print()


if __name__ == "__main__":
    main()
