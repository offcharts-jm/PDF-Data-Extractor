import tkinter as tk
from tkinter import filedialog, messagebox
import PyPDF2
import pdfplumber
import pandas as pd
import os

# -----------------------------
# MAIN WINDOW
# -----------------------------
root = tk.Tk()
root.title("PDF Data Extractor")
root.geometry("500x400")
root.configure(bg="#050816")

# -----------------------------
# TITLE
# -----------------------------
title_label = tk.Label(
    root,
    text="PDF Data Extractor",
    font=("Segoe UI", 16, "bold"),
    fg="#FFFFFF",
    bg="#050816"
)
title_label.pack(pady=20)

# -----------------------------
# SELECT PDF BUTTON + LABEL
# -----------------------------
def choose_file():
    file_path = filedialog.askopenfilename(
        title="Select PDF",
        filetypes=[("PDF files", "*.pdf")]
    )
    if file_path:
        file_label.config(text=f"Selected: {file_path}")
        root.selected_file = file_path
    else:
        file_label.config(text="No file selected")
        root.selected_file = None

select_btn = tk.Button(
    root,
    text="Select PDF",
    command=choose_file,
    bg="#2563EB",
    fg="white",
    padx=10,
    pady=5
)
select_btn.pack(pady=10)

file_label = tk.Label(
    root,
    text="No file selected",
    fg="#9CA3AF",
    bg="#050816"
)
file_label.pack()

# -----------------------------
# ACTION DROPDOWN
# -----------------------------
action_var = tk.StringVar(value="Extract text")

actions = [
    "Extract text",
    "Extract tables",
    "Convert to CSV",
    "Convert to TXT",
    "Convert to JSON"
]

action_label = tk.Label(
    root,
    text="Choose Action:",
    fg="#FFFFFF",
    bg="#050816"
)
action_label.pack(pady=(20, 5))

action_dropdown = tk.OptionMenu(root, action_var, *actions)
action_dropdown.config(bg="#1F2937", fg="white", activebackground="#374151")
action_dropdown.pack()

# -----------------------------
# EXTRACTION FUNCTIONS
# -----------------------------
def extract_text(pdf_path):
    text = ""
    with open(pdf_path, "rb") as f:
        reader = PyPDF2.PdfReader(f)
        for page in reader.pages:
            text += page.extract_text() or ""
    return text

def extract_tables(pdf_path):
    tables = []
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            table = page.extract_table()
            if table:
                tables.append(table)
    return tables

# -----------------------------
# RUN BUTTON (REAL LOGIC)
# -----------------------------
def run_action():
    if not hasattr(root, "selected_file") or root.selected_file is None:
        messagebox.showwarning("No file", "Please select a PDF first.")
        return

    pdf_path = root.selected_file
    action = action_var.get()

    base = os.path.splitext(pdf_path)[0]

    try:
        # ---------------- TEXT ----------------
        if action == "Extract text":
            text = extract_text(pdf_path)
            out_path = base + "_text.txt"
            with open(out_path, "w", encoding="utf-8") as f:
                f.write(text)
            messagebox.showinfo("Done", f"Text extracted:\n{out_path}")

        # ---------------- TABLES ----------------
        elif action == "Extract tables":
            tables = extract_tables(pdf_path)
            if not tables:
                messagebox.showinfo("No tables", "No tables found in this PDF.")
                return

            out_path = base + "_tables.csv"
            df = pd.DataFrame(tables[0])
            df.to_csv(out_path, index=False)
            messagebox.showinfo("Done", f"Tables extracted:\n{out_path}")

        # ---------------- CSV ----------------
        elif action == "Convert to CSV":
            text = extract_text(pdf_path)
            out_path = base + ".csv"
            df = pd.DataFrame({"text": [text]})
            df.to_csv(out_path, index=False)
            messagebox.showinfo("Done", f"Saved as CSV:\n{out_path}")

        # ---------------- TXT ----------------
        elif action == "Convert to TXT":
            text = extract_text(pdf_path)
            out_path = base + ".txt"
            with open(out_path, "w", encoding="utf-8") as f:
                f.write(text)
            messagebox.showinfo("Done", f"Saved as TXT:\n{out_path}")

        # ---------------- JSON ----------------
        elif action == "Convert to JSON":
            text = extract_text(pdf_path)
            out_path = base + ".json"
            pd.DataFrame({"text": [text]}).to_json(out_path, indent=4)
            messagebox.showinfo("Done", f"Saved as JSON:\n{out_path}")

    except Exception as e:
        messagebox.showerror("Error", f"Something went wrong:\n{e}")

run_btn = tk.Button(
    root,
    text="Run",
    command=run_action,
    bg="#22C55E",
    fg="white",
    padx=20,
    pady=8
)
run_btn.pack(pady=25)

# -----------------------------
# START APP
# -----------------------------
root.mainloop()
