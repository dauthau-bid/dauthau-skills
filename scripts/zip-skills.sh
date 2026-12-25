#!/usr/bin/env bash
set -euo pipefail

plugin=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)
mkdir -p -- "$plugin/dist"
tmp=$(mktemp -d "${TMPDIR:-/tmp}/dauthau-skills.XXXXXX")
trap 'rm -rf -- "$tmp"' EXIT

cd -- "$plugin/skills"
for skill in tim-goi-thau tra-gia-va-doi-thu co-nen-du-thau ra-soat-ho-so-moi-thau \
  sau-nop-thau viec-ben-moi-thau tra-cuu-phap-ly chuan-bi-ho-so-du-thau \
  viet-ho-so-du-thau soat-cheo-ho-so-du-thau; do
  zip -q -X -r "$tmp/$skill.zip" "$skill" references
  mv -- "$tmp/$skill.zip" "$plugin/dist/$skill.zip"
  printf 'dist/%s.zip\n' "$skill"
done
