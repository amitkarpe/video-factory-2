"""Private details that must never reach a model prompt or a film (POLICY.md; Issue 4 stress test).
One list, used twice: tools/repo_digest.py replaces them in the digest, press/validate.py refuses them in a spec."""
import os
import re

PATTERNS = [
    ("email", re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}"), "<email>"),
    ("ip", re.compile(r"(?<![\d.])(?:\d{1,3}\.){3}\d{1,3}(?![\d])"), "<ip>"),
    ("account-id", re.compile(r"(?<!\d)\d{12}(?!\d)"), "<account-id>"),
    ("host", re.compile(r"\b[a-z0-9-]+(?:\.[a-z0-9-]+)*\.(?:internal|corp|lan|intra|local|compute\.amazonaws\.com|elb\.amazonaws\.com|rds\.amazonaws\.com)\b", re.I), "<host>"),
]
# Organisation names are private, so they are not in Git. One word per line in
# ~/.config/video-factory-2/org-words.txt (or the file named by VF2_ORG_WORDS).
_org_file = os.environ.get("VF2_ORG_WORDS", os.path.expanduser("~/.config/video-factory-2/org-words.txt"))
try:
    _org_words = [w.strip() for w in open(_org_file) if w.strip() and not w.startswith("#")]
except OSError:
    _org_words = []
if not _org_words:
    import sys
    print(f"warning: no organisation words in {_org_file}; org names will not be redacted", file=sys.stderr)
if _org_words:
    PATTERNS.append(("org", re.compile(r"\b\w*(?:" + "|".join(map(re.escape, _org_words)) + r")\w*\b", re.I), "<org>"))
PLACEHOLDERS = list(dict.fromkeys([p for _, _, p in PATTERNS] + ["<org>"]))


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
