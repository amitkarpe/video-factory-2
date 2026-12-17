#!/bin/sh
# The repo's check: the kit factory check, script syntax, opencode.json limits present. Exit 0 = pass.
set -eu
cd "$(dirname "$0")"
~/git/manager/kit/check-factory.sh .
python3 -B -c "import ast,sys; [ast.parse(open(f).read(), f) for f in ('tools/check_video.py','tools/narrate.py')]" && echo "ok: python syntax"
for f in tools/run_report.sh tools/opencode-standalone ci.sh; do sh -n "$f"; done && echo "ok: shell syntax"
jq -e '.enabled_providers==["opencode"] and (.model|test("^opencode/.*-free$")) and .experimental.image_generate==false and .experimental.video_generate==false and ([.permissions[]|select(.effect=="deny")]|length)>=15' opencode.json >/dev/null && echo "ok: opencode.json limits"
git diff --quiet -- package-lock.json || { echo "FAIL: package-lock.json changed"; exit 1; }
grep -q '"hyperframes": "0.9.20"' package.json && echo "ok: pinned toolchain"
# Raw-file rule (Amit, 4 Dec 2026): no media in Git. The 4 Goal 1 screenshots in brief/screens/ are the only exception.
! git ls-files | grep -E -i '\.(mp4|mov|wav|mp3|webm|gif|webp|png|jpe?g)$' | grep -v '^brief/screens/' | grep -q . || { echo "FAIL: media file tracked in Git"; exit 1; }
echo "ok: no media in Git"
