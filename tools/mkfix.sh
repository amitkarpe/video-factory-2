#!/bin/sh
# usage (from the repo root): tools/mkfix.sh <slug> <items-file>  -> prints the path of a review-fix brief for the script worker
sed "s#{RUN}#runs/$1#g" press/briefs/review-fix.md | python3 -c "import sys;t=sys.stdin.read();print(t.replace('{ITEMS}',open('$2').read()))" > ~/.AGENTS-temp/video-factory-2/briefs/$1-fix.md; echo ~/.AGENTS-temp/video-factory-2/briefs/$1-fix.md
