#!/usr/bin/env python3
"""
word_count — evidence collector

Counts the words a crawler sees in the raw HTML, without running JavaScript.
Stdlib only.
"""
from __future__ import annotations

import json
import sys
from html.parser import HTMLParser

from fetch_page import fetch_page

SKIP = {"script", "style", "noscript", "template", "svg", "title"}


class _Text(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.skip: list[str] = []
        self.parts: list[str] = []

    def handle_starttag(self, tag, attrs):
        if tag in SKIP:
            self.skip.append(tag)

    def handle_endtag(self, tag):
        if tag in self.skip:
            while self.skip.pop() != tag:
                pass

    def handle_data(self, data):
        if not self.skip:
            self.parts.append(data)


def count_words(html: str) -> int:
    """Count words containing at least one letter or digit."""
    parser = _Text()
    parser.feed(html)
    parser.close()
    return sum(any(c.isalnum() for c in w) for w in " ".join(parser.parts).split())


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("usage: word_count.py <url>", file=sys.stderr)
        sys.exit(2)
    page = fetch_page(sys.argv[1])
    ok = page["error"] is None
    print(json.dumps({
        "url": page["final_url"],
        "status": page["status"],
        "words_without_js": count_words(page["html"]) if ok else None,
        "error": page["error"],
    }, indent=2))
    sys.exit(0 if ok else 1)
