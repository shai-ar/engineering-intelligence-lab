#!/bin/sh
# Copyright © 2026 Shailesh Arora. All rights reserved.
set -eu
umask 077
if [ "$#" -ne 2 ]; then
    echo "Usage: build-deb.sh HELIX.pyz OUTPUT.deb" >&2
    exit 64
fi
here=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd)
payload=$1
output=$2
case "$output" in
    *.deb) ;;
    *) exit 64 ;;
esac
test -f "$payload" && test ! -L "$payload" || exit 65
# Validate the entry point without executing the payload.
python3 -I -c '
import sys, zipfile
with zipfile.ZipFile(sys.argv[1]) as archive:
    entries = archive.namelist()
    if entries.count("__main__.py") != 1 or len(entries) != len(set(entries)):
        sys.exit("Invalid zip application")
' "$payload"
stage=$(mktemp -d -- "$(dirname -- "$output")/.helix.XXXXXXXX")
trap 'rm -rf -- "$stage"' EXIT
trap 'exit 1' HUP INT TERM
root=$stage/root
mkdir -p "$root/DEBIAN" "$root/usr/bin" "$root/usr/lib/helix" "$root/usr/share/doc/helix-reliability"
install -m 0644 "$payload" "$root/usr/lib/helix/helix.pyz"
install -m 0755 "$here/helix" "$root/usr/bin/helix-reliability"
install -m 0644 "$here/../../NOTICE.md" "$root/usr/share/doc/helix-reliability/copyright"
install -m 0644 "$here/../../THIRD_PARTY.md" "$root/usr/share/doc/helix-reliability/"
cat > "$root/DEBIAN/control" <<'CONTROL'
Package: helix-reliability
Version: 1.0.0-1
Architecture: all
Maintainer: HELIX Packaging <helix@invalid.example>
Depends: python3 (>= 3.11)
Section: utils
Priority: optional
Description: HELIX — Enterprise Reliability Intelligence & Control Plane
 Local reliability analysis and reservation laboratory.
CONTROL
chmod 0644 "$root/DEBIAN/control"
find "$root" -type d -exec chmod 0755 {} +
export SOURCE_DATE_EPOCH="${SOURCE_DATE_EPOCH:-1767225600}"
find "$root" -exec touch -d "@$SOURCE_DATE_EPOCH" {} +
dpkg-deb --root-owner-group -Zxz --build "$root" "$stage/package.deb"
ln -T -- "$stage/package.deb" "$output"
