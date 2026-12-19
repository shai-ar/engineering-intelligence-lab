#!/bin/sh
# Copyright © 2026 Shailesh Arora. All rights reserved.
set -eu
umask 077
here=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
mkdir "$tmp/app"
echo 'import sys; print(sys.argv[1])' > "$tmp/app/__main__.py"
python3 -I -m zipapp "$tmp/app" -o "$tmp/helix.pyz"
for n in 1 2; do
    sh "$here/build-deb.sh" "$tmp/helix.pyz" "$tmp/$n.deb"
done
cmp "$tmp/1.deb" "$tmp/2.deb"
test "$(dpkg-deb -f "$tmp/1.deb" Version)" = 1.0.0-1
dpkg-deb -x "$tmp/1.deb" "$tmp/root"
test -x "$tmp/root/usr/bin/helix-reliability"
sh -n "$tmp/root/usr/bin/helix-reliability"
test -s "$tmp/root/usr/share/doc/helix-reliability/copyright"
cmp "$tmp/helix.pyz" "$tmp/root/usr/lib/helix/helix.pyz"
test "$(/usr/bin/python3 -I "$tmp/root/usr/lib/helix/helix.pyz" serve)" = serve
if sh "$here/build-deb.sh" "$tmp/helix.pyz" "$tmp/1.deb" >/dev/null 2>&1; then
    exit 1
fi
cmp "$tmp/1.deb" "$tmp/2.deb"
