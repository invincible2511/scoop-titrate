# Install bucket/titrate.json with Scoop, then use it. Run by both workflows.
$ErrorActionPreference = "Stop"
Invoke-Expression "& {$(Invoke-RestMethod get.scoop.sh)} -RunAsAdmin"
$env:PATH = "$env:USERPROFILE\scoop\shims;$env:PATH"
scoop install (Join-Path $PSScriptRoot "bucket/titrate.json")
titrate --version
if ($LASTEXITCODE -ne 0) { throw "titrate --version failed" }
$first = (titrate route "write a rubric for my essay task" | Select-Object -First 1)
if ($first -notmatch "creating-assessment-rubrics") { throw "unexpected route: $first" }
