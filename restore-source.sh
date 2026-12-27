#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"
shasum -a 256 -c SHA256SUMS
dest="${1:-Pando-source}"
test ! -e "$dest" || { echo "目标目录已存在，请换一个目录。" >&2; exit 1; }
mkdir -p "$dest"
for archive in Pando-v1.0.0-source.zip Pando-v1.0.0-assets.zip Pando-v1.0.0-media.zip Pando-v1.0.0-native.zip; do
  unzip -tq "$archive"
  unzip -oq "$archive" -d "$dest"
done
(cd "$dest" && shasum -a 256 -c source.sha256)
test -f "$dest/src/ios/Pando.xcodeproj/project.pbxproj"
echo "Pando v1.0.0 (build 69) source: $dest/src/ios/Pando.xcodeproj"
