; Swift Download Manager Pro installer
#define AppName "Swift Download Manager Pro"
#define AppVersion "2.0.0"
#define AppPublisher "Swift Download Manager"
#define AppExe "SwiftDownloadManager.exe"
#define HostExe "SwiftDMNativeHost.exe"

[Setup]
AppId={{A6C8B90E-87E4-4A9C-9E1B-DA5D34C8C201}
AppName={#AppName}
AppVersion={#AppVersion}
AppPublisher={#AppPublisher}
DefaultDirName={autopf}\Swift Download Manager Pro
DefaultGroupName={#AppName}
OutputDir=..\dist
OutputBaseFilename=SwiftDownloadManager_Setup
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
ArchitecturesInstallIn64BitMode=x64
PrivilegesRequired=lowest
UninstallDisplayIcon={app}\{#AppExe}

[Files]
Source: "..\dist\{#AppExe}"; DestDir: "{app}"; Flags: ignoreversion
Source: "..\dist\{#HostExe}"; DestDir: "{app}"; Flags: ignoreversion
Source: "..\browser\chrome_edge\*"; DestDir: "{app}\browser\chrome_edge"; Flags: ignoreversion recursesubdirs createallsubdirs
Source: "..\browser\firefox\*"; DestDir: "{app}\browser\firefox"; Flags: ignoreversion recursesubdirs createallsubdirs
Source: "..\README.txt"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{group}\Swift Download Manager Pro"; Filename: "{app}\{#AppExe}"
Name: "{autodesktop}\Swift Download Manager Pro"; Filename: "{app}\{#AppExe}"; Tasks: desktopicon

[Tasks]
Name: "desktopicon"; Description: "Create a desktop shortcut"; GroupDescription: "Additional icons:"; Flags: unchecked

[Run]
Filename: "{app}\{#AppExe}"; Description: "Launch Swift Download Manager Pro"; Flags: postinstall nowait skipifsilent
