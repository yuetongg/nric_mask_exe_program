# NRIC Masking Tool - Build Instructions

## Prerequisites

1. **Install Tesseract OCR**
   - Download from: https://github.com/UB-Mannheim/tesseract/wiki
   - Install to: `C:\Program Files\Tesseract-OCR\`
   - Make sure tesseract.exe is at `C:\Program Files\Tesseract-OCR\tesseract.exe`

2. **Python 3.8+** installed on your system

## Building the Executable

### Step 1: Install Dependencies

Open PowerShell in this directory and run:

```powershell
pip install -r requirements.txt
```

### Step 2: Build the EXE

Run one of the following commands:

**Option A: Using the spec file (recommended)**
```powershell
pyinstaller nric_masker.spec
```

**Option B: Using command line**
```powershell
pyinstaller --onefile --name NRIC_Masker --console main.py
```

### Step 3: Find Your Executable

After building, your executable will be located at:
```
dist\NRIC_Masker.exe
```

## Running the Program

1. Double-click `NRIC_Masker.exe` or run it from command line
2. A console window will appear showing the program is running
3. Copy any image containing an NRIC to your clipboard
4. The program will automatically detect and mask the NRIC
5. The masked image will replace the original in your clipboard
6. Press Ctrl+C in the console window to exit

## Important Notes

- **Tesseract OCR must be installed** for the program to work
- The program looks for Tesseract at `C:\Program Files\Tesseract-OCR\tesseract.exe`
- If Tesseract is installed elsewhere, you'll need to update the path in `main.py` before building

## Troubleshooting

### "Tesseract not found" error
- Verify Tesseract is installed at the correct path
- Update the path in `main.py` if needed:
  ```python
  pytesseract.pytesseract.tesseract_cmd = r"C:\Your\Path\To\tesseract.exe"
  ```

### Build fails
- Make sure all dependencies are installed: `pip install -r requirements.txt`
- Try updating PyInstaller: `pip install --upgrade pyinstaller`

### EXE is very large
- This is normal - the executable includes Python, OpenCV, and all dependencies
- Typical size: 100-200 MB

## Distribution

To distribute the program to other users:

1. Share the `NRIC_Masker.exe` file from the `dist` folder
2. **Important:** Users must have Tesseract OCR installed on their machines
3. Optionally, create an installer that bundles both the EXE and Tesseract OCR
