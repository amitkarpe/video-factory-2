#!/usr/bin/env python3
"""Make a bounded text digest of one git repository for the free models.

Usage: python3 tools/repo_digest.py <repo-dir> <out.md> [--max-bytes 60000]

- Reads only tracked files (git ls-files). Secret-like files are left out by name.
- Skips binaries and big files. Stops at --max-bytes in total (README and docs first).
- Scans every included line for secret patterns. A hit means exit 2 and NO digest is
  written; the hit list shows file and line only, never the value.
- Each file is one chunk: "=== FILE <path> ===" then the text, so a fact can cite its source.
"""
import argparse, re, subprocess, sys, os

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
    left_out, chunks, hits, used = [], [], [], 0
    # the whole output must fit in cap: file list (at most 15%) and left-out list (at most 5%) are cut, headers count
    def clip(lines, limit):
        out, n = [], 0
        for ln in lines:
            if n + len(ln) + 1 > limit:
                out.append(f"... ({len(lines) - len(out)} more)")
                break
            out.append(ln); n += len(ln) + 1
        return out
    tree = "\n".join(clip(files, cap * 15 // 100))
    reserve = 2000 + len(tree) + cap * 5 // 100
    for f in files:
        if SKIP_NAME.search(f) or SKIP_EXT.search(f):
            left_out.append(f + " (name)")
            continue
        p = os.path.join(repo, f)
        # a symlink could point outside the repository (private notes): never follow it
        if os.path.islink(p) or not os.path.realpath(p).startswith(root + os.sep):
            left_out.append(f + " (symlink or outside the repository)")
            continue
        try:
            data = open(p, "rb").read()
        except OSError:
            continue
        if b"\0" in data or len(data) > 30000:
            left_out.append(f + " (binary or big)")
            continue
        text = data.decode("utf-8", "replace")
        for n, line in enumerate(text.split("\n"), 1):
            for name, rx in SECRET:
                if rx.search(line):
                    hits.append(f"{f}:{n} {name}")
        if used + len(text) + len(f) + 20 + reserve > cap:
            left_out.append(f + " (over size cap)")
            continue
        used += len(text) + len(f) + 20
        chunks.append(f"=== FILE {f} ===\n{text.rstrip()}\n")
    if hits:
        print("SECRET SCAN NOT CLEAN (no digest written):", file=sys.stderr)
        for h in hits:
            print("  " + h, file=sys.stderr)
        sys.exit(2)
    head = subprocess.run(["git", "-C", repo, "log", "-1", "--format=%h %ad", "--date=short"], capture_output=True, text=True).stdout.strip()
    left_out = clip(left_out, cap * 5 // 100)
    body = f"# DIGEST of {os.path.basename(os.path.abspath(repo))} (last commit {head})\n\n## File list ({len(files)} tracked files)\n{tree}\n\n## Left out\n" + ("\n".join(left_out) or "none") + "\n\n## Files\n\n" + "\n".join(chunks)
    open(out, "w").write(body)
    print(f"digest ok: {len(chunks)} files, {used} bytes of text, {len(left_out)} left out, secret scan clean -> {out}")


main()
