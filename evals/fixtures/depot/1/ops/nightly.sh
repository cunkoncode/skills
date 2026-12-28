#!/bin/sh
# Sends the takings of the pick-up point to the bookkeeper.
set -eu
cd /opt/depot
total=$(awk -F';' 'NR > 1 && $4 ~ /^coll/ { sum += $6 } END { printf "%.2f", sum }' out/*.csv)
printf 'takings so far: %s\n' "$total" | mail -s "Takings $(hostname)" books@example.com
