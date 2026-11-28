$ErrorActionPreference = "Stop"
$install = Join-Path $env:LOCALAPPDATA "Programs\SwiftDownloadManager"
$hostExe = Join-Path $install "SwiftDMNativeHost.exe"
if (!(Test-Path $hostExe)) { throw "Build first: $hostExe not found." }
$chromeId = Read-Host "Chrome/Edge extension ID (press Enter to skip)"
$firefoxId = Read-Host "Firefox extension ID (press Enter to skip)"
$manifest = @{
  name="com.swiftdm.host"; description="Swift Download Manager native messaging host"; path=$hostExe; type="stdio"
  allowed_origins=@()
  allowed_extensions=@()
}
if ($chromeId) { $manifest.allowed_origins=@("chrome-extension://$chromeId/") }
if ($firefoxId) { $manifest.allowed_extensions=@($firefoxId) }
$manifestPath=Join-Path $install "com.swiftdm.host.json"
$manifest | ConvertTo-Json -Depth 5 | Set-Content -Encoding UTF8 $manifestPath
$keys=@()
if($chromeId){$keys+= "HKCU:\Software\Google\Chrome\NativeMessagingHosts\com.swiftdm.host"}
if($chromeId){$keys+= "HKCU:\Software\Microsoft\Edge\NativeMessagingHosts\com.swiftdm.host"}
if($firefoxId){$keys+= "HKCU:\Software\Mozilla\NativeMessagingHosts\com.swiftdm.host"}
foreach($key in $keys){New-Item -Path $key -Force | Out-Null; Set-Item -Path $key -Value $manifestPath}
Write-Host "Native messaging host registered. Load the matching unpacked browser extension from browser\chrome_edge or browser\firefox."
