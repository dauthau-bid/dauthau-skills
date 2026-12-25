#!/usr/bin/env bash
set -euo pipefail

plugin=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)
mkdir -p -- "$plugin/dist"
tmp=$(mktemp -d "${TMPDIR:-/tmp}/dauthau-skills.XXXXXX")
trap 'rm -rf -- "$tmp"' EXIT

rm -f -- "$plugin"/dist/*.zip
cd -- "$plugin/skills"
shopt -s nullglob
for file in */SKILL.md; do
  skill=${file%/SKILL.md}
  zip -q -X -r "$tmp/$skill.zip" "$skill" references
  mv -- "$tmp/$skill.zip" "$plugin/dist/$skill.zip"
  printf 'dist/%s.zip\n' "$skill"
done
