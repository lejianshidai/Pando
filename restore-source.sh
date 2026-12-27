#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"
here="$PWD"
shasum -a 256 -c SHA256SUMS
dest="${1:-Pando-source}"
test ! -e "$dest" || { echo "目标目录已存在，请换一个目录。" >&2; exit 1; }
git clone --depth 1 --branch v1.0.12 https://github.com/nano-muse/nanoMuse.git "$dest"
test "$(git -C "$dest" rev-parse HEAD)" = 4c702503dbd14f5b09d0f62dce9387175c6b3f98
git -C "$dest" submodule update --init --recursive android/deps/ish android/deps/proot
rm -rf "$dest/android/src/ios"
for archive in Pando-iOS-1.0.19-source.zip Pando-iOS-1.0.19-assets.zip Pando-iOS-1.0.19-media.zip; do
  unzip -oq "$here/$archive" -d "$dest"
done
mkdir -p "$dest/scripts"
cp "$here/pando-tools-selftest.py" "$here/pando-artifact-selftest.py" "$dest/scripts/"
test -f "$dest/android/src/ios/Minis.xcodeproj/project.pbxproj"
echo "Pando 1.0.19 iOS source restored: $dest/android/src/ios/Minis.xcodeproj"
