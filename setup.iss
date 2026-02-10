[Setup]
AppName=HondaECU
AppVersion=2.0
AppPublisher=MCU Innovations Inc
DefaultDirName={autopf}\HondaECU
DefaultGroupName=HondaECU
OutputDir=Output
OutputBaseFilename=Setup_HondaECU_v2
Compression=lzma
SolidCompression=yes
ArchitecturesInstallIn64BitMode=x64
DisableProgramGroupPage=yes

[Files]
Source: "dist\HondaECU_v2.exe"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{group}\HondaECU"; Filename: "{app}\HondaECU_v2.exe"
Name: "{autodesktop}\HondaECU"; Filename: "{app}\HondaECU_v2.exe"; Tasks: desktopicon

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Flags: unchecked

[Run]
Filename: "{app}\HondaECU_v2.exe"; Description: "{cm:LaunchProgram,HondaECU}"; Flags: nowait postinstall skipifsilent
