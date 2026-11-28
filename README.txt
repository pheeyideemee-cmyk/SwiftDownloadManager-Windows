SWIFT DOWNLOAD MANAGER PRO — BROWSER CAPTURE BUILD
====================================================

WHAT IS INCLUDED
- Windows desktop download manager source
- Chrome and Microsoft Edge Manifest V3 extension
- Firefox extension package
- Native Messaging host that passes browser URLs to the desktop app
- Windows build and native-host registration scripts

BUILD
1. Install Python 3.10+ on Windows and ensure the "py" launcher is available.
2. Extract this ZIP.
3. Double-click build_windows.bat.
4. The build creates:
   dist\SwiftDownloadManager.exe
   dist\SwiftDMNativeHost.exe
   and copies both to %LOCALAPPDATA%\Programs\SwiftDownloadManager

INSTALL CHROME / EDGE EXTENSION
1. Open chrome://extensions or edge://extensions.
2. Turn on Developer mode.
3. Choose Load unpacked and select browser\chrome_edge.
4. Copy the extension ID shown on the extensions page.
5. Open PowerShell in the extracted project folder, then run:
   .\installer\register_native_host.ps1
6. Enter the Chrome/Edge extension ID when prompted. For Edge, the same ID is valid if the same unpacked folder is loaded there; otherwise register the Edge ID in the script's Chrome/Edge prompt (both registries are configured).

INSTALL FIREFOX EXTENSION
1. In Firefox, open about:debugging#/runtime/this-firefox.
2. Choose Load Temporary Add-on and select browser\firefox\manifest.json.
3. The Firefox manifest uses swiftdm@example.invalid as its extension ID.
4. Run register_native_host.ps1 and enter swiftdm@example.invalid at the Firefox prompt.
   Temporary add-ons may need to be loaded again after Firefox restarts.

HOW TO USE
- Start SwiftDownloadManager.exe.
- Visit a webpage with accessible direct media links.
- Click the extension icon; detected links appear in the popup.
- Click Download to send a link to the desktop queue.
- You can also right-click a direct media link and choose "Send link to Swift Download Manager".

IMPORTANT LIMITATIONS
- The extension detects directly accessible HTTP/HTTPS media URLs exposed by page video/audio elements, source elements, links, and browser resource timing.
- It cannot guarantee detection of every site or player.
- DRM-protected, encrypted, access-controlled, or otherwise restricted streams are not bypassed.
- HLS/DASH segmented streaming, browser-cookie authenticated downloads, and video sites that require special extraction are not implemented in this build.
- This version has single-stream downloads. Pause/resume depends on server HTTP Range support. Multi-connection acceleration is a future engine upgrade.
- Extension capture sends URLs to the desktop app; it does not secretly download or monitor private browser activity.
