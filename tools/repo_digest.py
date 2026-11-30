#!/usr/bin/env python3
"""Make a bounded text digest of one git repository for the free models.

Usage: python3 tools/repo_digest.py <repo-dir> <out.md> [--max-bytes 60000]

- Reads only tracked files (git ls-files). Secret-like files are left out by name.
- Skips binaries and big files. Stops at --max-bytes in total (README and docs first).
- Scans every line for secret patterns. A file with a hit is left out whole (listed by file:line,
  never the value), so what a model reads is always scan-clean.
- Each file is one chunk: "=== FILE <path> ===" then the text, so a fact can cite its source.
"""
import argparse, re, subprocess, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "press"))
from redact import redact

SKIP_NAME = re.compile(r"(^|/)(\.env($|\.)|id_(rsa|ed25519)|.*\.(pem|key|p12|pfx|tfstate|tfvars|kdbx)$|credentials|\.npmrc|\.netrc|secrets?\.)", re.I)
SKIP_EXT = re.compile(r"\.(png|jpe?g|gif|webp|ico|pdf|zip|gz|tgz|mp4|mov|wav|mp3|woff2?|ttf|lock|svg)$", re.I)
SECRET = [
    ("aws-key", re.compile(r"\b(AKIA|ASIA)[0-9A-Z]{16}\b")),
    ("github-token", re.compile(r"\b(ghp|gho|ghs|ghu|github_pat)_[A-Za-z0-9_]{20,}")),
    ("api-key", re.compile(r"\bsk-[A-Za-z0-9_-]{20,}")),
    ("slack-token", re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{10,}")),
    ("google-key", re.compile(r"\bAIza[0-9A-Za-z_-]{30,}")),
    ("private-key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("assigned-secret", re.compile(r"(?i)\b(password|passwd|secret|token|api[_-]?key)\b\s*[:=]\s*[\"']?(?=[A-Za-z0-9/+_\-]*\d)[A-Za-z0-9/+_\-]{16,}(?![A-Za-z0-9/+_\-]*\()")),
]
PRIORITY = [r"^readme", r"^(docs?|doc)/", r"^(agents|claude|policy|intent|spec|goals|context)\.md$", r"\.md$", r"^[^/]+$", r"."]


SAFE = {}


def rp(path):
    """Redacted file name, unique per file (two files that differ only in a private detail get "~2", no space: the fact checker needs one word)."""
    if path not in SAFE:
        name, k = redact(path)[0], 2
        base = name
        while name in SAFE.values():
            name, k = f"{base}~{k}", k + 1
        SAFE[path] = name
    return SAFE[path]


def rank(path):
    for i, p in enumerate(PRIORITY):
        if re.search(p, path, re.I):
            return i
    return len(PRIORITY)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("repo"); ap.add_argument("out"); ap.add_argument("--max-bytes", type=int, default=60000)
    a = ap.parse_args()
    repo, out, cap = a.repo, a.out, a.max_bytes
    root = os.path.realpath(repo)
    files = subprocess.run(["git", "-C", repo, "ls-files", "-z"], capture_output=True, text=True, check=True).stdout.split("\0")
    files = sorted([f for f in files if f], key=lambda f: (rank(f), f))
    left_out, chunks, hits, used, redacted = [], [], [], 0, {}
    # the whole output must fit in cap: file list (at most 15%) and left-out list (at most 5%) are cut, headers count
    def clip(lines, limit):
        out, n = [], 0
        for ln in lines:
            if n + len(ln) + 1 > limit:
                out.append(f"... ({len(lines) - len(out)} more)")
                break
            out.append(ln); n += len(ln) + 1
        return out
    tree = "\n".join(clip([rp(f) for f in files], cap * 15 // 100))
    reserve = 2000 + len(tree) + cap * 5 // 100
    for f in files:
        if SKIP_NAME.search(f) or SKIP_EXT.search(f):
            left_out.append(rp(f) + " (name)")
            continue
        p = os.path.join(repo, f)
        # a symlink could point outside the repository (private notes): never follow it
        if os.path.islink(p) or not os.path.realpath(p).startswith(root + os.sep):
            left_out.append(rp(f) + " (symlink or outside the repository)")
            continue
        try:
            data = open(p, "rb").read()
        except OSError:
            continue
        if b"\0" in data or len(data) > 30000:
            left_out.append(rp(f) + " (binary or big)")
            continue
        original = data.decode("utf-8", "replace")
        # scan the ORIGINAL text first: a substitution must never hide a secret from the scan
        fh = [f"{f}:{n} {name}" for n, line in enumerate(original.split("\n"), 1) for name, rx in SECRET if rx.search(line)]
        if fh:  # a file with a secret-like line is left out whole; the digest itself stays scan-clean
            hits.extend(fh)
            left_out.append(rp(f) + " (secret-pattern hit, file left out)")
            continue
        text, found = redact(original)
        for k, n in found.items():
            redacted[k] = redacted.get(k, 0) + n
        if used + len(text) + len(f) + 20 + reserve > cap:
            left_out.append(rp(f) + " (over size cap)")
            continue
        used += len(text) + len(f) + 20
        chunks.append(f"=== FILE {rp(f)} ===\n{text.rstrip()}\n")
    if hits:
        print(f"secret scan: {len(hits)} line(s) in files left out of the digest (file:line only, never the value):", file=sys.stderr)
        for h in hits:
            print("  " + h, file=sys.stderr)
    head = subprocess.run(["git", "-C", repo, "log", "-1", "--format=%h %ad", "--date=short"], capture_output=True, text=True).stdout.strip()
    left_out = clip(left_out, cap * 5 // 100)
    body = f"# DIGEST of {os.path.basename(os.path.abspath(repo))} (last commit {head})\n\n## File list ({len(files)} tracked files)\n{tree}\n\n## Redacted before reading (counts only): " + (", ".join(f"{k} {n}" for k, n in redacted.items()) or "none") + "\n\n## Left out\n" + ("\n".join(left_out) or "none") + "\n\n## Files\n\n" + "\n".join(chunks)
    open(out, "w").write(body)
    print(f"digest ok: {len(chunks)} files, {used} bytes of text, {len(left_out)} left out, secret scan clean, redacted {redacted or 'none'} -> {out}")


main()
