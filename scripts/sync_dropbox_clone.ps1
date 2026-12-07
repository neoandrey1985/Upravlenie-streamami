# Sync the Dropbox git clone of Upravlenie-streamami to origin/main (binaries + frontend/docs).
# Run on Windows after every release merge:
#   cd C:\Users\Андрей\Dropbox\Upravlenie-streamami
#   powershell -ExecutionPolicy Bypass -File .\scripts\sync_dropbox_clone.ps1
$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot\..
Write-Host "Fetching origin..."
git fetch origin
$before = (git rev-parse HEAD).Trim()
git checkout main
git reset --hard origin/main
$after = (git rev-parse HEAD).Trim()
Write-Host "HEAD: $before -> $after"
# Spot-check Support docs
$docs = @(
  'frontend\docs\Руководство_пользователя_Управление_стримами_и_командами.docx',
  'frontend\docs\Иллюстрированное_описание_Управление_стримами_и_командами.docx',
  'frontend\docs\Презентация_приложения.pptx',
  'frontend\docs\Обзор_приложения.mp4',
  'Руководство_пользователя_Управление_стримами_и_командами.docx',
  'Презентация_приложения.pptx'
)
foreach ($f in $docs) {
  if (Test-Path $f) {
    $i = Get-Item $f
    Write-Host ("OK  {0,12:N0}  {1}" -f $i.Length, $f)
  } else {
    Write-Host "MISSING $f"
  }
}
# APP_VERSION from frontend
$m = Select-String -Path 'frontend\index.html' -Pattern "APP_VERSION='([^']+)'" | Select-Object -First 1
if ($m) { Write-Host "APP_VERSION =" $m.Matches[0].Groups[1].Value }
Write-Host "Done. Rebuild local stack if needed: docker compose up -d --build"
