# Distribution Guide

## Option 1: Distribute EXE Only (Quick & Simple)

### What to share:
- `dist\NRIC_Masker.exe`
- A README with Tesseract installation instructions

### User must do:
1. Install Tesseract OCR from: https://github.com/UB-Mannheim/tesseract/wiki
2. Run `NRIC_Masker.exe`

**Pros:** Simple, one file
**Cons:** Users must manually install Tesseract

---

## Option 2: Create Professional Installer (Recommended)

### Steps:

1. **Download Inno Setup:**
   - Get it from: https://jrsoftware.org/isdl.php
   - Install Inno Setup on your computer

2. **Build the installer:**
   - Right-click `installer_script.iss`
   - Select "Compile" (if Inno Setup is installed)
   - Or open Inno Setup and load `installer_script.iss`

3. **Find the installer:**
   - Look in `installer_output\NRIC_Masker_Setup.exe`

4. **Distribute:**
   - Share `NRIC_Masker_Setup.exe` (single installer file)
   - The installer will check for Tesseract and guide users

**Pros:** Professional, checks for dependencies, creates uninstaller
**Cons:** Requires Inno Setup to build

---

## Option 3: Portable ZIP Package

### Package contents:
```
NRIC_Masker_Portable/
├── NRIC_Masker.exe
├── README.txt (installation instructions)
└── tesseract_download_link.txt
```

**Pros:** No installation needed
**Cons:** Still requires Tesseract OCR

---

## Option 4: Bundle with Tesseract (Advanced)

You could bundle Tesseract OCR directly with your app, but:
- Tesseract is ~80MB
- Requires modifying `main.py` to look for bundled Tesseract
- Legal: Check Tesseract's Apache 2.0 license compliance

---

## Recommended Approach:

**For casual sharing:** Use Option 1 (just the EXE + instructions)

**For professional distribution:** Use Option 2 (Inno Setup installer)

The installer will:
- Create Start Menu shortcuts
- Create Desktop shortcut
- Check if Tesseract is installed
- Guide users to install Tesseract if missing
- Provide proper uninstall capability
