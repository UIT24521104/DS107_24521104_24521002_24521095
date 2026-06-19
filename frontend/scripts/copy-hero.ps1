$src = "C:\Users\hi\.cursor\projects\e-DS107-WEB2\assets\c__Users_hi_AppData_Roaming_Cursor_User_workspaceStorage_db0027b15f1db7e882fd890631701b3f_images_image-f5404138-476d-449e-80a8-bbedd181609f.png"
$dst = Join-Path $PSScriptRoot "public\hero-banner.png"
if (Test-Path $src) {
  Copy-Item -Force $src $dst
  Write-Host "Copied hero image to $dst"
} else {
  Write-Warning "Source image not found: $src"
}
