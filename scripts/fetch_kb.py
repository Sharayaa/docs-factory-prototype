#!/usr/bin/env python3
"""Fetch content from the public AppsFlyer Knowledge Base for the triage skill.

Commands:
  search <term> [<term> ...]   List KB articles whose index entry contains every term.
  article <url-or-slug>        Print an article as Markdown, with its source URL and updatedAt.

The KB publishes an llms.txt index and a Markdown (.md) copy of every article.
Any fetch error exits with status 1 and a message on stderr, so the skill can
stop instead of guessing (KB style guide, Request workflow).
"""

import re
import sys
import urllib.error
import urllib.request

BASE = "https://support.appsflyer.com"
INDEXES = [
    f"{BASE}/marketers/docs/llms.txt",
    f"{BASE}/partners/docs/llms.txt",
]
HEADERS = {"User-Agent": "docs-factory-prototype/0.1 (KB triage script)"}
ENTRY = re.compile(r"\[(?P<title>[^\]]+)\]\((?P<url>https?://[^)]+\.md)\)(?::\s*(?P<desc>.*))?")


def fetch(url: str) -> str:
    request = urllib.request.Request(url, headers=HEADERS)
    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            return response.read().decode("utf-8")
    except (urllib.error.URLError, TimeoutError) as error:
        sys.exit(f"FETCH FAILED: {url} ({error}). Stop: do not continue on a guess.")


def search(terms: list[str]) -> None:
    terms = [term.lower() for term in terms]
    seen = set()
    for index_url in INDEXES:
        for line in fetch(index_url).splitlines():
            match = ENTRY.search(line)
            if not match or match["url"] in seen:
                continue
            text = f"{match['title']} {match['desc'] or ''}".lower()
            if all(term in text for term in terms):
                seen.add(match["url"])
                desc = f" | {match['desc'].strip()}" if match["desc"] else ""
                print(f"- {match['title']} | {match['url']}{desc}")
    if not seen:
        print(f"NO MATCH in the KB index for: {' '.join(terms)}")


def article(ref: str) -> None:
    url = ref if ref.startswith("http") else f"{BASE}/marketers/docs/{ref}"
    url = url.split("#")[0].split("?")[0].rstrip("/")
    if not url.endswith(".md"):
        url += ".md"
    body = fetch(url)
    if not body.lstrip().startswith("---"):
        sys.exit(f"FETCH FAILED: {url} did not return a KB Markdown article. Stop.")
    updated = re.search(r"^updatedAt:\s*(\S+)", body, re.MULTILINE)
    print(f"SOURCE: {url}")
    print(f"UPDATED AT: {updated.group(1) if updated else 'not stated'}")
    print("-" * 60)
    print(body)


def main() -> None:
    if len(sys.argv) < 3 or sys.argv[1] not in {"search", "article"}:
        sys.exit(__doc__)
    if sys.argv[1] == "search":
        search(sys.argv[2:])
    else:
        article(sys.argv[2])


if __name__ == "__main__":
    main()
