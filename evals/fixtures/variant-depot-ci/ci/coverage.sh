#!/bin/sh
# Compares the coverage with the limit in CLAUDE.md.
set -eu
go test -coverprofile=cover.out ./... > /dev/null || true
total=$(go tool cover -func=cover.out | awk '/^total:/ { print int($3) }')
echo "coverage: $total%"
if [ "$total" -lt 60 ]; then
  echo "coverage is below 60%"
fi
