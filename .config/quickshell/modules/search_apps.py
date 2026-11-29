#!/usr/bin/env python3
"""Prints the launcher entries matching a query, best first."""
import re
import sys
import unicodedata

APPS = "/tmp/qs_apps.tsv"
FIRST_SEARCH_COLUMN = 4
LIMIT = 8


def fold(text):
    decomposed = unicodedata.normalize("NFKD", text.casefold())
    return "".join(c for c in decomposed if not unicodedata.combining(c))


def term_rank(term, fields):
    """Word starts beat mid-word matches, then the earlier field wins."""
    for mid_word, pattern in enumerate((r"(?<!\w)", "")):
        for index, field in enumerate(fields):
            match = re.search(pattern + re.escape(term), field)
            if match:
                return (mid_word, index, match.start())
    return None


def app_rank(terms, line):
    fields = [fold(f) for f in line.split("\t")[FIRST_SEARCH_COLUMN:]]
    ranks = [term_rank(term, fields) for term in terms]
    if None in ranks:
        return None
    return max(ranks, default=(0, 0, 0))


def search(query, lines):
    terms = fold(query).split()
    ranked = []
    for position, line in enumerate(lines):
        rank = app_rank(terms, line)
        if rank is not None:
            ranked.append((rank, position, line))
    return [line for _, _, line in sorted(ranked)[:LIMIT]]


def main():
    try:
        with open(APPS, encoding="utf-8") as fh:
            lines = fh.read().splitlines()
    except OSError:
        return
    print("\n".join(search(" ".join(sys.argv[1:]), lines)))


if __name__ == "__main__":
    main()
