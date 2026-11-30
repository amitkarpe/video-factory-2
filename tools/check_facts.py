#!/usr/bin/env python3
"""Check a fact sheet against the digest it was written from.

Usage: python3 tools/check_facts.py <facts.md> <digest.md> [--min 12]

A fact line looks like:
  - F3 | <claim in plain words> | src: <path> | quote: "<text copied from that file>"
For every fact the checker needs: a unique id, a src path that is a FILE chunk in the digest,
and a quote that appears word for word (spaces and line breaks ignored) inside that chunk.
Prints OK or one PROBLEM line per fault. Exit 1 on any problem.
"""
import argparse, re, sys


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("facts"); ap.add_argument("digest"); ap.add_argument("--min", type=int, default=12)
    a = ap.parse_args()
    facts, digest, minimum = open(a.facts).read(), open(a.digest).read(), a.min
    chunks = {}
    for m in re.finditer(r"=== FILE (.+?) ===\n(.*?)(?=\n=== FILE |\Z)", digest, re.S):
        chunks[m.group(1)] = norm(m.group(2))
    problems, seen, n = [], set(), 0
    for line in facts.split("\n"):
        if not re.match(r"\s*-\s*F\d+\s*\|", line):
            continue
        n += 1
        m = re.match(r"\s*-\s*(F\d+)\s*\|\s*(.+?)\s*\|\s*src:\s*(\S+)\s*\|\s*quote:\s*\"(.+)\"\s*$", line)
        if not m:
            problems.append(f"bad format: {line[:70]}")
            continue
        fid, claim, src, quote = m.groups()
        if fid in seen:
            problems.append(f"{fid}: duplicate id")
        seen.add(fid)
        if src not in chunks:
            problems.append(f"{fid}: src {src} is not in the digest")
        elif norm(quote) not in chunks[src]:
            problems.append(f"{fid}: quote not found word for word in {src}")
        if len(norm(quote)) < 12:
            problems.append(f"{fid}: quote too short to prove anything")
    if n < minimum:
        problems.append(f"only {n} facts, need at least {minimum}")
    if problems:
        for p in problems:
            print("PROBLEM: " + p)
        sys.exit(1)
    print(f"OK: {n} facts, every quote found word for word")


main()
