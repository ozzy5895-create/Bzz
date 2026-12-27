
[Setup]
AppName=Bzz
AppVersion=1.0.0
DefaultDirName={autopf}\Bzz
DefaultGroupName=Bzz
UninstallDisplayIcon={app}\Bzz.exe
Compression=lzma2
SolidCompression=yes
OutputDir=Output
OutputBaseFilename=BzzSetup
WizardStyle=modern

[Files]
Source: "dist\Bzz\*"; DestDir: "{app}"; Flags: recursesubdirs ignoreversion

[Icons]
Name: "{autodesktop}\Bzz"; Filename: "{app}\Bzz.exe"
Name: "{group}\Bzz"; Filename: "{app}\Bzz.exe"

[Run]
Filename: "{app}\Bzz.exe"; Description: "Launch Bzz"; Flags: postinstall nowait skipifsilent
