#!/bin/bash
# Every pre-live check, in parallel where it can be: the text check, regression and search sets (test.py), the crawl of
# every page on five devices (qa_crawl.js), the visible spacing on 17 pages against its baseline (spacing.js) and
# Lighthouse on the pages named (default #art-21). Exits 1 if any fails.
# With --ship, pushes the working branch and then main once everything has passed.
#   bash check.sh [--ship] ["#next-amendment" ...]
cd "$(dirname "$0")"
SHIP=0; PAGES=()
for a in "$@"; do if [ "$a" = --ship ]; then SHIP=1; else PAGES+=("$a"); fi; done
[ ${#PAGES[@]} -eq 0 ] && PAGES=("#art-21")
bash serve.sh; mkdir -p lh
t0=$(date +%s)
python3 test.py > lh/test.log 2>&1 & T=$!
node qa_crawl.js > lh/crawl.log 2>&1 & C=$!
node spacing.js > lh/spacing.log 2>&1 & S=$!
( for pg in "${PAGES[@]}"; do echo "== $pg"; bash lh.sh "http://localhost:8766/preview.html$pg" || exit 1; done ) > lh/lh.log 2>&1 & L=$!
wait $T; t=$?; wait $C; c=$?; wait $S; s=$?; wait $L; l=$?
grep -E "^earlier versions|errors|search test|Error|failed" lh/test.log | tail -6
cat lh/crawl.log lh/spacing.log; grep -E "^==|^mobile|^desktop|accessibility" lh/lh.log
echo "checks: test $t, crawl $c, spacing $s, lighthouse $l, in $(( $(date +%s) - t0 ))s"
[ $t -eq 0 ] && [ $c -eq 0 ] && [ $s -eq 0 ] && [ $l -eq 0 ] || { echo "NOT READY: a check failed"; exit 1; }
if [ $SHIP -eq 1 ]; then
  git -C .. diff --quiet && git -C .. diff --cached --quiet || { echo "uncommitted changes: commit first"; exit 1; }
  B=$(git -C .. rev-parse --abbrev-ref HEAD)
  for i in 1 2 3 4; do git -C .. push -q -u origin "$B" && git -C .. push -q origin HEAD:main && break; sleep $((2**i)); done || { echo "push failed"; exit 1; }
  echo "pushed $B and main at $(git -C .. rev-parse --short HEAD)"
fi
