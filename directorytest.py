#!/usr/bin/env python3
"""
Directory Inventory Tool for Windows
Reports: total files, folders, size, largest file, and file types.
"""

import os
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
from collections import Counter


def get_folder_size(path):
    """Calculate total size of all files in directory (bytes)."""
    total = 0
    for dirpath, dirnames, filenames in os.walk(path):
        for f in filenames:
            fp = os.path.join(dirpath, f)
            # skip if it is symbolic link on systems that support it
            if not os.path.islink(fp):
                try:
                    total += os.path.getsize(fp)
                except OSError:
                    pass
    return total


def format_size(size_bytes):
    """Convert bytes to human-readable string."""
    for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
        if size_bytes < 1024.0:
            return f"{size_bytes:.2f} {unit}"
        size_bytes /= 1024.0
    return f"{size_bytes:.2f} PB"


def scan_directory(path):
    """Scan directory and return inventory statistics."""
    total_files = 0
    total_folders = 0
    total_size = 0
    largest_file = None
    largest_size = 0
    extensions = Counter()

    for dirpath, dirnames, filenames in os.walk(path):
        total_folders += len(dirnames)
        total_files += len(filenames)

        for f in filenames:
            fp = os.path.join(dirpath, f)
            try:
                fsize = os.path.getsize(fp)
            except OSError:
                continue

            total_size += fsize

            if fsize > largest_size:
                largest_size = fsize
                largest_file = fp

            _, ext = os.path.splitext(f)
            ext = ext.lower()
            if ext:
                extensions[ext] += 1
            else:
                extensions['(no extension)'] += 1

    return {
        'total_files': total_files,
        'total_folders': total_folders,
        'total_size': total_size,
        'largest_file': largest_file,
        'largest_size': largest_size,
        'extensions': extensions,
    }


def run_inventory():
    """Open folder dialog and run the inventory."""
    root = tk.Tk()
    root.withdraw()  # hide main window

    folder = filedialog.askdirectory(title="Select a folder to inventory")
    if not folder:
        return  # user cancelled

    # Show a simple "scanning" window so the app doesn't feel frozen
    scan_win = tk.Toplevel()
    scan_win.title("Scanning...")
    scan_win.geometry("300x80")
    scan_win.resizable(False, False)
    tk.Label(scan_win, text=f"Scanning:\n{folder}", wraplength=280).pack(expand=True)
    scan_win.update()

    result = scan_directory(folder)
    scan_win.destroy()

    # Build report
    report_lines = []
    report_lines.append("=" * 60)
    report_lines.append("DIRECTORY INVENTORY REPORT")
    report_lines.append("=" * 60)
    report_lines.append(f"Path: {folder}")
    report_lines.append("")
    report_lines.append(f"Total files:    {result['total_files']:,}")
    report_lines.append(f"Total folders:  {result['total_folders']:,}")
    report_lines.append(f"Total size:     {format_size(result['total_size'])}")
    report_lines.append("")
    if result['largest_file']:
        rel_path = os.path.relpath(result['largest_file'], folder)
        report_lines.append(f"Largest file:   {rel_path}")
        report_lines.append(f"Largest size:   {format_size(result['largest_size'])}")
    else:
        report_lines.append("Largest file:   N/A")
    report_lines.append("")
    report_lines.append("File types found:")
    report_lines.append("-" * 40)
    for ext, count in result['extensions'].most_common():
        report_lines.append(f"  {ext:<20} {count:>6,}")
    report_lines.append("=" * 60)

    report_text = "\n".join(report_lines)

    # Display results in a scrollable window
    result_win = tk.Tk()
    result_win.title("Directory Inventory Results")
    result_win.geometry("650x500")

    text_area = scrolledtext.ScrolledText(result_win, wrap=tk.WORD, font=("Consolas", 10))
    text_area.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
    text_area.insert(tk.END, report_text)
    text_area.configure(state='disabled')

    btn_frame = tk.Frame(result_win)
    btn_frame.pack(pady=5)

    def copy_to_clipboard():
        result_win.clipboard_clear()
        result_win.clipboard_append(report_text)
        messagebox.showinfo("Copied", "Report copied to clipboard.")

    def save_report():
        save_path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")],
            title="Save Report"
        )
        if save_path:
            with open(save_path, 'w', encoding='utf-8') as f:
                f.write(report_text)
            messagebox.showinfo("Saved", f"Report saved to:\n{save_path}")

    tk.Button(btn_frame, text="Copy to Clipboard", command=copy_to_clipboard).pack(side=tk.LEFT, padx=5)
    tk.Button(btn_frame, text="Save to File", command=save_report).pack(side=tk.LEFT, padx=5)
    tk.Button(btn_frame, text="Close", command=result_win.destroy).pack(side=tk.LEFT, padx=5)

    result_win.mainloop()


if __name__ == "__main__":
    run_inventory()