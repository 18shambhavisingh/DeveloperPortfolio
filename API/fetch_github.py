#!/usr/bin/env python3
"""Fetch GitHub profile data from the GitHub REST API and save the JSON responses.

This script demonstrates the full request/response cycle:
  1. build an HTTP GET request with the required headers,
  2. read and decode the JSON body,
  3. handle HTTP errors, rate limits, timeouts and invalid JSON,
  4. save the raw response plus a readable summary for documentation.

It only uses the Python standard library, so it runs on any machine with
Python 3.8+ and no extra packages.

Usage:
    python fetch_github.py
    python fetch_github.py --user 18shambhavisingh
    python fetch_github.py --user octocat --out ./data
"""

from __future__ import annotations

import argparse
import json
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

API_ROOT = "https://api.github.com"
HEADERS = {
    "Accept": "application/vnd.github+json",
    "User-Agent": "DeveloperPortfolio-CSE103",
}


def get_json(url: str) -> tuple[object, dict[str, str]]:
    """Return (decoded_json, response_headers) or exit with a clear error."""
    request = urllib.request.Request(url, headers=HEADERS)
    try:
        with urllib.request.urlopen(request, timeout=15) as response:
            body = response.read().decode("utf-8")
            return json.loads(body), dict(response.headers)
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            sys.exit(f"Error 404: resource not found -> {url}")
        if exc.code == 403:
            remaining = exc.headers.get("X-RateLimit-Remaining", "0")
            reset = exc.headers.get("X-RateLimit-Reset", "unknown")
            sys.exit(
                "Error 403: GitHub rate limit reached "
                f"(remaining={remaining}, reset epoch={reset}). "
                "Wait for the limit to reset or use an authenticated token."
            )
        sys.exit(f"Error: HTTP {exc.code} {exc.reason} -> {url}")
    except urllib.error.URLError as exc:
        sys.exit(f"Error: network problem -> {exc.reason}")
    except TimeoutError:
        sys.exit(f"Error: request timed out -> {url}")
    except json.JSONDecodeError as exc:
        sys.exit(f"Error: response was not valid JSON -> {exc}")


def write_json(path: Path, payload: object) -> None:
    path.write_text(
        json.dumps(payload, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )


def build_summary(user: dict, repos: list[dict], fetched_at: str) -> str:
    """Turn the raw JSON into a human-readable report."""
    top_repos = sorted(
        repos,
        key=lambda repo: (repo.get("stargazers_count", 0), repo.get("updated_at", "")),
        reverse=True,
    )[:5]

    languages = sorted(
        {repo["language"] for repo in repos if repo.get("language")}
    )

    lines = [
        "GitHub API summary",
        "=" * 60,
        f"Fetched at      : {fetched_at}",
        f"Profile         : {user.get('html_url')}",
        f"Name            : {user.get('name') or '(not set)'}",
        f"Username        : {user.get('login')}",
        f"Bio             : {user.get('bio') or '(not set)'}",
        f"Company         : {user.get('company') or '(not set)'}",
        f"Location        : {user.get('location') or '(not set)'}",
        f"Public repos    : {user.get('public_repos', 0)}",
        f"Followers       : {user.get('followers', 0)}",
        f"Following       : {user.get('following', 0)}",
        f"Account created : {user.get('created_at', 'unknown')}",
        f"Languages used  : {', '.join(languages) if languages else 'none detected'}",
        "",
        "Most recently active / most starred repositories",
        "-" * 60,
    ]

    if not top_repos:
        lines.append("No public repositories returned.")
    for repo in top_repos:
        lines.append(
            f"- {repo.get('name')}  "
            f"[{repo.get('language') or 'no language'}]  "
            f"stars={repo.get('stargazers_count', 0)}  "
            f"updated={repo.get('updated_at', 'unknown')}"
        )
        description = repo.get("description")
        if description:
            lines.append(f"    {description}")

    lines.append("")
    lines.append("Data source: GitHub REST API v3 (https://api.github.com)")
    return "\n".join(lines) + "\n"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Fetch a GitHub profile and repositories via the REST API."
    )
    parser.add_argument(
        "--user",
        default="18shambhavisingh",
        help="GitHub username to fetch (default: 18shambhavisingh)",
    )
    parser.add_argument(
        "--out",
        default=str(Path(__file__).resolve().parent),
        help="Directory for the JSON and summary files (default: script folder)",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    out_dir = Path(args.out).expanduser().resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    user_url = f"{API_ROOT}/users/{args.user}"
    repos_url = f"{API_ROOT}/users/{args.user}/repos?per_page=100&sort=updated"

    print(f"GET {user_url}")
    user, headers = get_json(user_url)
    if not isinstance(user, dict):
        sys.exit("Error: unexpected response shape for the user endpoint.")

    print(f"GET {repos_url}")
    repos, _ = get_json(repos_url)
    if not isinstance(repos, list):
        sys.exit("Error: unexpected response shape for the repositories endpoint.")

    fetched_at = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")

    write_json(out_dir / "github_response.json", user)
    write_json(out_dir / "repos_response.json", repos)

    summary = build_summary(user, repos, fetched_at)
    (out_dir / "api_summary.txt").write_text(summary, encoding="utf-8")

    print()
    print(summary)
    print(f"Saved raw responses and summary to {out_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
