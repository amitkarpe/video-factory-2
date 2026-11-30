"""Private details that must never reach a model prompt or a film (POLICY.md; Issue 4 stress test).
One list, used twice: tools/repo_digest.py replaces them in the digest, press/validate.py refuses them in a spec."""
import re

PATTERNS = [
    ("email", re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}"), "<email>"),
    ("ip", re.compile(r"(?<![\d.])(?:\d{1,3}\.){3}\d{1,3}(?![\d])"), "<ip>"),
    ("account-id", re.compile(r"(?<!\d)\d{12}(?!\d)"), "<account-id>"),
    ("org", re.compile(r"\b\w*(?:ihis|synapxe)\w*\b", re.I), "<org>"),
    ("host", re.compile(r"\b[a-z0-9-]+(?:\.[a-z0-9-]+)*\.(?:internal|corp|lan|intra|local|compute\.amazonaws\.com|elb\.amazonaws\.com|rds\.amazonaws\.com)\b", re.I), "<host>"),
]
PLACEHOLDERS = [p for _, _, p in PATTERNS]


def redact(text):
    """Return (clean text, {kind: count}). Counts only, never the values."""
    counts = {}
    for kind, rx, ph in PATTERNS:
        text, n = rx.subn(ph, text)
        if n:
            counts[kind] = n
    return text, counts


def find(text):
    return [kind for kind, rx, _ in PATTERNS if rx.search(text)] + [p for p in PLACEHOLDERS if p in text]
