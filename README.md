# PDF Data Extractor

A lightweight Windows application that extracts text, tables, and structured data from PDF files.  
Built with Python, Tkinter, PyPDF2, pdfplumber, and pandas.

This tool is designed for simplicity — select a PDF, choose an action, and extract your data instantly.

---

# Features

- Extract all text from any PDF
- Extract tables using pdfplumber
- Convert PDF content to:
  - CSV
  - TXT
  - JSON
- Clean, simple GUI
- Windows EXE included (no Python required)
- Fast, lightweight, and beginner‑friendly

---

# Download

Download the latest version from the **Releases** page:

👉 https://github.com/offcharts-jm/PDF-Data-Extractor/releases

*(Replace `YOUR_USERNAME` with your GitHub username.)*

---

# How to Use

1. Open the app  
2. Click **Select PDF**  
3. Choose an action from the dropdown  
4. Click **Run**  
5. Your extracted file will be saved next to the original PDF

---

# Folder Structure

PDF-Data-Extractor/
│
├── app.py
├── README.md
│
├── dist/
│   ├── app.exe
│   └── app/        # Required DLLs and dependencies

---

## 🛠️ Running From Source (Developers)

Install dependencies:

pip install pypdf2 pdfplumber pandas

Run the app:

python app.py

---

# Tech Stack

- Python 3
- Tkinter (GUI)
- PyPDF2
- pdfplumber
- pandas
- PyInstaller (for EXE build)

---

# Build Your Own EXE

pyinstaller --windowed --onedir app.py

Or compressed with UPX:

pyinstaller --windowed --onedir --upx-dir "C:\upx\win64" app.py

---

## 📄 License

MIT License

---

# Author

**Jeremy Okeke**  
PDF Data Extractor — v1.0
