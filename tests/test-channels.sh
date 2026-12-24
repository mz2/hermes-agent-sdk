#!/usr/bin/env bash
set -eu
script=$(realpath "$(dirname "$0")/../scripts/release-channels")
python3 "$(dirname "$script")/../tests/test-edge-revisions.py"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cd "$tmp"

for version in 1.1.0 1.1.1 1.1.23 1.10.0 2.0.0; do
    echo "$version" > VERSION
    [[ $(bash "$script") == "latest/stable,${version%%.*}/stable" ]]
done
for version in '' 0.9.0 v1.1.0 1.1 01.1.0 1.02.0 1.1.00 1.1.0-rc.1 1.1.0+build \
               2026.9.24 2026.5.29.2 canary.20261224T064601Z-v1.1.0 $'1.1.0\n2.0.0'; do
    echo "$version" > VERSION
    if bash "$script" 2>/dev/null; then
        echo "Unexpected stable release for '$version'" >&2
        exit 1
    fi
done
