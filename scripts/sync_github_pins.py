#!/usr/bin/env python3
"""Sync GitHub profile pins into Jekyll data in exact pinned order."""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parent.parent
OUTPUT_PATH = REPO_ROOT / "_data" / "github_pinned_repos.json"
IMAGE_DIR = REPO_ROOT / "files" / "pics" / "pages" / "github"
GRAPHQL_URL = "https://api.github.com/graphql"
QUERY = """
query($login: String!) {
  user(login: $login) {
    pinnedItems(first: 12, types: REPOSITORY) {
      nodes {
        ... on Repository {
          name
          url
          openGraphImageUrl
          primaryLanguage {
            name
          }
        }
      }
    }
  }
}
"""


def fetch_graphql_with_token(login: str, token: str) -> dict:
    body = json.dumps({"query": QUERY, "variables": {"login": login}}).encode("utf-8")
    request = urllib.request.Request(
        GRAPHQL_URL,
        data=body,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "djpardis-sync-github-pins",
        },
        method="POST",
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.loads(response.read().decode("utf-8"))


def fetch_graphql_with_gh(login: str) -> dict:
    result = subprocess.run(
        [
            "gh",
            "api",
            "graphql",
            "-F",
            f"login={login}",
            "-f",
            f"query={QUERY}",
        ],
        check=True,
        capture_output=True,
        text=True,
    )
    return json.loads(result.stdout)


def fetch_pins(login: str) -> list[dict[str, str]]:
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        payload = fetch_graphql_with_token(login, token)
    else:
        payload = fetch_graphql_with_gh(login)

    if payload.get("errors"):
        raise RuntimeError(f"GitHub GraphQL error: {payload['errors']}")

    user = (payload.get("data") or {}).get("user")
    if not user:
        raise RuntimeError(f"GitHub user {login!r} not found")

    nodes = user["pinnedItems"]["nodes"]
    pins = [
        {
            "name": node["name"],
            "url": node["url"],
            "image": node["openGraphImageUrl"],
            "language": (node.get("primaryLanguage") or {}).get("name", ""),
        }
        for node in nodes
        if node
    ]
    if not pins:
        raise RuntimeError(f"GitHub returned no pinned repositories for {login!r}")
    return pins


def fetch_bytes(url: str) -> bytes | None:
    request = urllib.request.Request(url, headers={"User-Agent": "curl/8"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(request, timeout=60) as response:
                return response.read()
        except urllib.error.HTTPError as error:
            if error.code not in (429, 500, 502, 503, 504):
                raise
            time.sleep(2 ** (attempt + 1))
        except urllib.error.URLError:
            if attempt == 2:
                return None
            time.sleep(2 ** (attempt + 1))
    return None


def download_image(pin: dict[str, str], previous_url: str | None) -> None:
    """Store the Open Graph card locally because GitHub renders it on demand.

    GitHub rate-limits rendering of uncached cards with HTTP 429, so a failed
    download falls back to the previously synced card URL, then to the
    existing local file.
    """
    IMAGE_DIR.mkdir(parents=True, exist_ok=True)
    path = IMAGE_DIR / f"{pin['name']}.png"
    for url in dict.fromkeys(u for u in (pin["image"], previous_url) if u):
        data = fetch_bytes(url)
        if data is not None:
            path.write_bytes(data)
            pin["source_image"] = url
            break
    else:
        if not path.exists():
            raise RuntimeError(f"Could not download a card for {pin['name']}")
        print(f"Kept existing card for {pin['name']} (GitHub returned 429)")
        pin["source_image"] = previous_url or pin["image"]
    pin["image"] = "/" + path.relative_to(REPO_ROOT).as_posix()


def prune_stale_images(pins: list[dict[str, str]]) -> None:
    if not IMAGE_DIR.exists():
        return
    expected = {f"{pin['name']}.png" for pin in pins}
    for path in IMAGE_DIR.glob("*.png"):
        if path.name not in expected:
            path.unlink()


def load_previous_urls() -> dict[str, str]:
    if not OUTPUT_PATH.exists():
        return {}
    previous = json.loads(OUTPUT_PATH.read_text(encoding="utf-8"))
    return {
        pin["name"]: pin.get("source_image") or pin["image"]
        for pin in previous
        if (pin.get("source_image") or pin["image"]).startswith("http")
    }


def sync(login: str) -> None:
    previous_urls = load_previous_urls()
    pins = fetch_pins(login)
    for pin in pins:
        download_image(pin, previous_urls.get(pin["name"]))
    prune_stale_images(pins)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(
        json.dumps(pins, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    names = ", ".join(pin["name"] for pin in pins)
    print(f"Wrote {len(pins)} pinned repositories ({names}) to {OUTPUT_PATH}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Sync GitHub pinned repositories in profile order."
    )
    parser.add_argument("--login", default="djpardis")
    parser.add_argument(
        "--allow-fallback",
        action="store_true",
        help="Keep existing data file if syncing from GitHub fails.",
    )
    args = parser.parse_args()

    try:
        sync(args.login)
    except Exception as error:
        if args.allow_fallback and OUTPUT_PATH.exists():
            print(
                f"Warning: GitHub pin sync failed ({error}); keeping existing {OUTPUT_PATH}",
                file=sys.stderr,
            )
            return
        raise


if __name__ == "__main__":
    main()
