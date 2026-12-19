# HELIX — Enterprise Reliability Intelligence & Control Plane

Copyright © 2026 Shailesh Arora. All rights reserved.

## Local service templates

Use only on an isolated single-operator machine. The loopback reservation API
accepts local requests without identity verification. Other local processes
can read or modify its data. Never forward port 8080. Keep test mode disabled
and clear inherited HELIX settings before installation. Use a private encrypted
volume, one new state directory per operator, and one service per database.
The database, WAL and shared memory files belong together. Stop the service
before moving data. Uninstalling the launcher must retain these files.

Verify the archive against the approved build digest before installation.
Use a trusted CPython 3.11+ interpreter and check its absolute path and version
on the target machine. Run the archive with `python3 -I helix.pyz serve`.
On Unix, have an authorized administrator install the archive as
`/opt/helix/helix.pyz` with root ownership, mode 0644 and root-owned 0755
ancestors. Install only the matching template from `packaging/os`. Review
paths before activation. These are deployment templates requiring native
validation. No installer is executed by building the archive.

## Linux systemd

Verify `/usr/bin/python3`. Install `helix.service` as root-owned mode 0644 at
`/etc/systemd/system/helix.service`. Run `systemd-analyze verify /etc/systemd/system/helix.service`,
`systemctl daemon-reload` and `systemctl enable --now helix.service` with service
management authorization. Inspect `systemctl status helix.service`.
Systemd manages a dynamic identity and private state under `/var/lib/helix`.
The IP restrictions require kernel and service-manager support. Check those
controls on the host. To retire, run `systemctl disable --now helix.service`,
archive the unit outside the unit search path and run `systemctl daemon-reload`.
Keep the managed state directory intact.

## macOS launchd

As a standard user, create `$HOME/Library/Application Support/HELIX` with mode
0700. Set the plist WorkingDirectory to this absolute path and replace the
Python path if necessary. Place the edited plist at
`$HOME/Library/LaunchAgents/local.helix.control.plist` with mode 0600.
Use the logged-in user's terminal.

```sh
agent="$HOME/Library/LaunchAgents/local.helix.control.plist"
plutil -lint "$agent" && launchctl bootstrap "gui/$(id -u)" "$agent"
launchctl print "gui/$(id -u)/local.helix.control"
```

For removal run `launchctl bootout "gui/$(id -u)" "$agent"` and move the plist
outside LaunchAgents. This agent starts at login and ends at logout.

## FreeBSD rc

Use an existing restricted service identity named `_helix`. Have an
administrator prepare `/var/db/helix` owned by this account with mode 0700,
verify the Python executable in `procname` and install the rc script
`helix` as `/usr/local/etc/rc.d/helix` owned by root with mode 0555.
Enable with `sysrc helix_enable=YES`, then use `service helix start` and
`service helix status`. For removal use `service helix stop`, set
`sysrc helix_enable=NO` and archive the rc script outside the service path.

## Windows PowerShell

Use an existing standard account. An administrator should place the reviewed
script and archive in `%ProgramFiles%\HELIX` with only administrator write
access. Adjust the script's Python path to the approved system installation
before signing according to local policy. Provision a new private state folder
once in a standard PowerShell session. Stop on any error.

```powershell
$ErrorActionPreference = 'Stop'
$state = Join-Path $env:LOCALAPPDATA 'HELIX'
New-Item -ItemType Directory -Path $state | Out-Null
$sid = [Security.Principal.WindowsIdentity]::GetCurrent().User.Value
icacls.exe $state /inheritance:r /grant:r "*${sid}:(OI)(CI)F"
if ($LASTEXITCODE -ne 0) { throw 'Private directory setup failed' }
& "$env:ProgramFiles\HELIX\Start-Helix.ps1"
```

Stop the foreground process with Ctrl+C. For automatic startup, use Task
Scheduler to create a per-user task named HELIX at logon, running only while
the user is logged in, without elevation or stored passwords. Use the full
system PowerShell executable path and arguments
`-NoProfile -NonInteractive -File "C:\Program Files\HELIX\Start-Helix.ps1"`
with the actual installation path. Prevent overlapping runs. To retire, end
the task, verify Python has stopped and remove only that task.

## Acceptance and removal

Check that only 127.0.0.1 port 8080 is listening for this process and that
`http://127.0.0.1:8080/readyz` returns HTTP 200. Verify that only the service
identity can access state. Restart and confirm readiness and inventory
persistence. After removal verify the listener is gone, retain a verified
encrypted backup and archive the executable only after all users have stopped it.
