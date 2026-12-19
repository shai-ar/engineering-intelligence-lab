# HELIX — Enterprise Reliability Intelligence & Control Plane

Copyright © 2026 Shailesh Arora. All rights reserved.

These private laboratory recipes package a trusted HELIX 1.0.0 zip application.
Verify its source and digest before building. The launcher uses the system
Python 3.11 or later in isolated mode and a private file creation mask.
No service is registered or started. Run `helix-reliability serve` as an ordinary user.
Keep the loopback default. For a database override, set `HELIX_DB` to a
path inside a directory accessible only to that user. Optional backup
libraries are outside these packages.

## Debian

Run from the HELIX source root with GNU coreutils and dpkg-deb installed.

```sh
sh packaging/linux/test-deb.sh
sh packaging/linux/build-deb.sh helix.pyz helix-reliability_1.0.0-1_all.deb
dpkg-deb --info helix-reliability_1.0.0-1_all.deb
dpkg-deb --contents helix-reliability_1.0.0-1_all.deb
```

The builder refuses an occupied output path. Use identical input bytes,
toolchain and SOURCE_DATE_EPOCH for repeatable output. The timestamp defaults
to 2026-01-01 UTC. The Maintainer field uses a reserved example domain pending
an authorized contact.
Check the target package database and executable paths before installation.

## RPM and Alpine templates

Stage helix.pyz, packaging/linux/helix, NOTICE.md and THIRD_PARTY.md together
by basename in a private build directory. On an RPM builder, set the source
directory to that staged directory and use the recipe from the source root.

```sh
rpmbuild -bb --define "_sourcedir $STAGE" packaging/linux/helix.spec
```

On Alpine, copy packaging/linux/APKBUILD.in into the staged directory as
APKBUILD. Replace the checksum placeholder with SHA-512 entries for the four
verified inputs using `abuild checksum`. Review the checksums independently.
Use only an authorized build environment with existing signing arrangements.

The Debian smoke test uses a synthetic payload and compares two builds,
extracts files, checks metadata and runs the extracted application. It does
not install the package. RPM and Alpine builds require separate verification.
All formats require dependency, licensing, signature and installation checks
before release.
