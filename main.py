import os
import shutil
from pathlib import Path
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

# Lightweight rule-based "AI" categorization using filename keywords + extensions.
CATEGORIES = {
    "Documents": {".pdf", ".doc", ".docx", ".txt", ".rtf", ".odt"},
    "Spreadsheets": {".xls", ".xlsx", ".csv", ".ods"},
    "Presentations": {".ppt", ".pptx", ".odp"},
    "Images": {".png", ".jpg", ".jpeg", ".gif", ".bmp", ".webp", ".svg"},
    "Videos": {".mp4", ".mkv", ".mov", ".avi", ".webm"},
    "Audio": {".mp3", ".wav", ".aac", ".flac", ".ogg"},
    "Archives": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "Code": {".py", ".js", ".ts", ".html", ".css", ".java", ".cpp", ".json"},
}
KEYWORDS = {
    "Study": ["assignment", "notes", "lecture", "exam", "semester", "study"],
    "Work": ["invoice", "resume", "cv", "report", "meeting", "project"],
    "Personal": ["photo", "family", "personal", "travel", "memory"],
}

def classify(path: Path) -> str:
    name = path.stem.lower()
    for category, words in KEYWORDS.items():
        if any(word in name for word in words):
            return category
    for category, extensions in CATEGORIES.items():
        if path.suffix.lower() in extensions:
            return category
    return "Others"

def unique_destination(path: Path) -> Path:
    if not path.exists():
        return path
    stem, suffix, parent = path.stem, path.suffix, path.parent
    i = 1
    while (parent / f"{stem}_{i}{suffix}").exists():
        i += 1
    return parent / f"{stem}_{i}{suffix}"

class OrganizerApp:
    def __init__(self, root):
        self.root = root
        root.title("AI File Organizer")
        root.geometry("650x440")
        root.minsize(580, 400)
        self.folder = tk.StringVar()
        self.status = tk.StringVar(value="Choose a folder to scan.")
        self.preview = []

        ttk.Label(root, text="AI FILE ORGANIZER", font=("Segoe UI", 18, "bold")).pack(pady=(18,4))
        ttk.Label(root, text="Smart file sorting with filename clues and file-type detection").pack(pady=(0,15))
        row = ttk.Frame(root); row.pack(fill="x", padx=20)
        ttk.Entry(row, textvariable=self.folder).pack(side="left", fill="x", expand=True)
        ttk.Button(row, text="Browse…", command=self.browse).pack(side="left", padx=(8,0))
        ttk.Button(root, text="Scan & Preview", command=self.scan).pack(pady=12)
        self.tree = ttk.Treeview(root, columns=("file","category"), show="headings", height=12)
        self.tree.heading("file", text="File")
        self.tree.heading("category", text="Suggested folder")
        self.tree.column("file", width=390); self.tree.column("category", width=170)
        self.tree.pack(fill="both", expand=True, padx=20)
        ttk.Label(root, textvariable=self.status).pack(pady=8)
        ttk.Button(root, text="Organize Files", command=self.organize).pack(pady=(0,15))

    def browse(self):
        selected = filedialog.askdirectory()
        if selected: self.folder.set(selected)

    def scan(self):
        folder = Path(self.folder.get())
        if not folder.is_dir():
            messagebox.showerror("Choose folder", "Please select a valid folder."); return
        self.preview = []
        self.tree.delete(*self.tree.get_children())
        for item in folder.iterdir():
            if item.is_file():
                category = classify(item)
                self.preview.append((item, category))
                self.tree.insert("", "end", values=(item.name, category))
        self.status.set(f"Preview: {len(self.preview)} files found. Nothing has moved yet.")

    def organize(self):
        if not self.preview:
            messagebox.showinfo("Scan first", "Click Scan & Preview before organizing."); return
        moved = 0
        try:
            for source, category in self.preview:
                target_dir = source.parent / category
                target_dir.mkdir(exist_ok=True)
                target = unique_destination(target_dir / source.name)
                shutil.move(str(source), str(target))
                moved += 1
            self.preview = []
            self.tree.delete(*self.tree.get_children())
            self.status.set(f"Done! Organized {moved} files.")
            messagebox.showinfo("Completed", f"Successfully organized {moved} files.")
        except Exception as exc:
            messagebox.showerror("Error", str(exc))

if __name__ == "__main__":
    root = tk.Tk()
    OrganizerApp(root)
    root.mainloop()
