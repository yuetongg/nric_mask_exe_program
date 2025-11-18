; Inno Setup Script for NRIC Masker
; Download Inno Setup from: https://jrsoftware.org/isdl.php

[Setup]
AppName=NRIC Clipboard Masker
AppVersion=1.0
DefaultDirName={autopf}\NRIC Masker
DefaultGroupName=NRIC Masker
OutputDir=installer_output
OutputBaseFilename=NRIC_Masker_Setup
Compression=lzma2
SolidCompression=yes
ArchitecturesInstallIn64BitMode=x64

[Files]
Source: "dist\NRIC_Masker.exe"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{group}\NRIC Masker"; Filename: "{app}\NRIC_Masker.exe"
Name: "{group}\Uninstall NRIC Masker"; Filename: "{uninstallexe}"
Name: "{autodesktop}\NRIC Masker"; Filename: "{app}\NRIC_Masker.exe"

[Run]
Filename: "{app}\NRIC_Masker.exe"; Description: "Launch NRIC Masker"; Flags: postinstall nowait skipifsilent

[Code]
function InitializeSetup(): Boolean;
var
  TesseractPath: String;
begin
  TesseractPath := 'C:\Program Files\Tesseract-OCR\tesseract.exe';
  
  if not FileExists(TesseractPath) then
  begin
    if MsgBox('Tesseract OCR is required but not found.' + #13#10 + #13#10 +
              'Would you like to download it now?' + #13#10 + #13#10 +
              'You will be redirected to the Tesseract download page.', 
              mbConfirmation, MB_YESNO) = IDYES then
    begin
      ShellExec('open', 'https://github.com/UB-Mannheim/tesseract/wiki', '', '', SW_SHOW, ewNoWait, Result);
    end;
    
    MsgBox('Please install Tesseract OCR before running NRIC Masker.' + #13#10 + #13#10 +
           'Install location must be: C:\Program Files\Tesseract-OCR\', 
           mbInformation, MB_OK);
  end;
  
  Result := True;
end;
