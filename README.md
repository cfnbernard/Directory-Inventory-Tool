# Directory Inventory Tool

A simple Windows desktop app that scans a folder and shows you:

- Total number of files
- Total number of subfolders
- Total size (in human-readable units like MB/GB)
- The largest file and its size
- A breakdown of file types (extensions) and how many of each

No command line needed — it's all pop-up windows.

## Requirements

- Python 3 (comes with `tkinter` already included on Windows)
- No extra packages to install

## How to Run

1. Save the script as `inventory.py`
2. Double-click it, or run from a terminal:
   ```
   python inventory.py
   ```
3. A "Select a folder" window will open — choose the folder you want to inventory
4. A brief "Scanning..." window appears while it works
5. A results window opens showing the full report

## What You Can Do With the Results

- **Copy to Clipboard** — copies the report as text
- **Save to File** — saves the report as a `.txt` file
- **Close** — closes the results window

## Notes

- Scanning very large folders (lots of files) may take a little while — there's no progress bar, just the "Scanning..." message.
- Files that can't be read (permission errors, etc.) are silently skipped rather than crashing the app.
- Symbolic links are not counted toward total size.
