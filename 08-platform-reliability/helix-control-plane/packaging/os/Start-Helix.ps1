# Copyright © 2026 Shailesh Arora. All rights reserved.
# Interactive account only. The scheduled task uses the same restricted identity.
Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
$identity = [Security.Principal.WindowsIdentity]::GetCurrent()
$principal = [Security.Principal.WindowsPrincipal]::new($identity)
if ($principal.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)) {
    throw 'Use an unelevated account.'
}
$state = Join-Path ([Environment]::GetFolderPath('LocalApplicationData')) 'HELIX'
$folder = Get-Item -LiteralPath $state -Force
if (-not $folder.PSIsContainer -or ($folder.Attributes -band [IO.FileAttributes]::ReparsePoint)) {
    throw 'Expected a private local directory.'
}
$acl = Get-Acl -LiteralPath $state
if (-not $acl.AreAccessRulesProtected -or $acl.GetOwner([Security.Principal.SecurityIdentifier]) -ne $identity.User) {
    throw 'A protected directory owned by the operator is required.'
}
foreach ($rule in $acl.GetAccessRules($true, $true, [Security.Principal.SecurityIdentifier])) {
    if ($rule.AccessControlType -eq 'Allow' -and $rule.IdentityReference -ne $identity.User) {
        throw 'Only the operator may access this data directory.'
    }
}
foreach ($item in (Get-ChildItem Env:HELIX_*)) {
    Remove-Item -LiteralPath $item.PSPath
}
$env:HELIX_DB = Join-Path $state 'reservations.sqlite3'
$env:HELIX_HOST = '127.0.0.1'
$env:HELIX_TEST_MODE = '0'
$python = Join-Path $env:ProgramFiles 'Python311\python.exe'
$archive = Join-Path $env:ProgramFiles 'HELIX\helix.pyz'
& $python -I $archive serve
exit $LASTEXITCODE
