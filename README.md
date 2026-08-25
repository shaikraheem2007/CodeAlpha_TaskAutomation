# JPG File Organizer

## 1. Project Title
**JPG File Organizer** — A Python Command-Line Tool for Automated File Sorting

## 2. Project Description
JPG File Organizer is a simple, beginner-friendly Python script that automates a common, repetitive task: finding all `.jpg` image files inside a folder and moving them into a separate destination folder. Instead of manually searching through a cluttered Downloads folder and dragging image files one by one, this tool does it in seconds — safely, and without overwriting existing files.

## 3. Problem Statement
Folders like "Downloads" or "Desktop" often become cluttered with a mix of file types — documents, screenshots, installers, and photos, all mixed together. Manually sorting out image files is repetitive, time-consuming, and error-prone (it's easy to accidentally overwrite a file with the same name). This project solves that problem through automation.

## 4. Objective
To build a Python script that automatically:
- Detects `.jpg` files in a given source folder (regardless of letter case).
- Moves them to a destination folder.
- Creates the destination folder if it doesn't exist.
- Avoids overwriting files with duplicate names.
- Reports a clear summary of what happened.

## 5. Features
- Prompts the user for a source and destination folder.
- Automatically creates the destination folder if it is missing.
- Detects `.jpg` files in any case combination (`.jpg`, `.JPG`, `.Jpg`, `.jPg`).
- Moves files using `shutil.move()`.
- Automatically renames files to avoid overwriting duplicates (`photo.jpg` → `photo_1.jpg`).
- Only scans the top level of the source folder (does not search subfolders).
- Displays a live log of each file as it is moved.
- Displays a final summary report (files found, moved, and failed).
- Shows how long the operation took.
- Handles errors gracefully without crashing (invalid paths, permission errors, etc.).

## 6. Technologies Used
- **Language:** Python 3
- **Libraries:** Only Python's built-in standard library (`os`, `shutil`, `time`)
- **Interface:** Command-Line Interface (CLI)

## 7. Python Concepts Used
- File handling (`os`, `shutil`)
- Functions and modular code design
- Loops (`for`, `while`)
- Conditional statements (`if` / `elif` / `else`)
- Exception handling (`try` / `except`)
- User input (`input()`)
- String methods (`.lower()`, `.strip()`, `.endswith()`)
- f-strings for formatted output
- The `if __name__ == "__main__":` entry-point pattern

## 8. Project Structure
```
jpg_file_organizer/
│
├── main.py            # The main Python application
├── README.md           # Project documentation (this file)
├── requirements.txt    # Dependency list (standard library only)
└── .gitignore          # Files/folders excluded from Git
```

## 9. Requirements
- Python 3.6 or higher
- No external packages required (see `requirements.txt`)

## 10. Installation
1. Download or clone this project folder onto your computer.
2. Make sure Python 3 is installed:
   ```
   python --version
   ```
3. No `pip install` steps are needed — the project uses only the standard library.

## 11. How to Run
Open a terminal / command prompt inside the project folder and run:
```
python main.py
```
On some systems (Linux/Mac) you may need to use:
```
python3 main.py
```

## 12. How the Program Works
1. The program displays a welcome banner.
2. It asks the user to type the **source folder path** (where the JPGs currently are).
3. It checks that the source folder actually exists. If not, it shows an error and stops safely.
4. It asks the user to type the **destination folder path** (where the JPGs should go).
5. If the destination folder doesn't exist, it is created automatically using `os.makedirs()`.
6. The program scans the source folder (top level only) and builds a list of every file ending in `.jpg`, regardless of case.
7. If no JPG files are found, it tells the user and stops.
8. Otherwise, it moves each file one by one using `shutil.move()`:
   - If a file with the same name already exists in the destination, the new file is renamed (`photo_1.jpg`, `photo_2.jpg`, ...) instead of overwriting it.
   - If a file can't be moved (permission error, file missing, etc.), the error is caught and logged, and the program continues with the remaining files.
9. Finally, it prints a summary: how many files were found, moved, failed, and how long it took.

## 13. Example Usage
```
Enter source folder path: C:\Users\Student\Downloads
Enter destination folder path: C:\Users\Student\Downloads\JPG_Files
```

## 14. Example Output
```
==================================================
           JPG FILE ORGANIZER
==================================================
This tool moves all .jpg files from a source folder
into a destination folder of your choice.
==================================================

Enter source folder path: C:\Users\Student\Downloads
Enter destination folder path: C:\Users\Student\Downloads\JPG_Files

Scanning for JPG files in:
  C:\Users\Student\Downloads

Found 3 JPG file(s). Starting move...

Moved: photo.jpg
Moved: image.JPG
Moved: picture.Jpg  ->  picture_1.Jpg (renamed, duplicate found)

==================================================
TASK COMPLETED
==================================================
Source Folder      : C:\Users\Student\Downloads
Destination Folder : C:\Users\Student\Downloads\JPG_Files
JPG Files Found    : 3
Files Moved        : 3
Files Failed       : 0
Time Taken         : 0.02 seconds
==================================================
```

## 15. Error Handling
The program is designed to never crash unexpectedly. It handles:
- **Invalid source path** — shows an error message and stops safely.
- **Source path is a file, not a folder** — shows an error message and stops safely.
- **Destination folder can't be created** (e.g., permission denied) — shows an error and stops safely.
- **Permission errors while reading the source folder** — reported clearly.
- **Permission errors while moving a specific file** — that file is marked as "failed", and the program continues with the rest.
- **A file that disappears mid-operation** (`FileNotFoundError`) — caught and reported.
- **General OS-level errors** during file creation or moving — caught using `OSError` and `shutil.Error`.

## 16. Duplicate File Handling
If a file with the same name already exists in the destination folder, the program does **not** overwrite it. Instead, it automatically generates a unique filename by appending a number before the file extension:
```
photo.jpg  already exists
photo.jpg  ->  photo_1.jpg
photo.jpg  ->  photo_2.jpg   (if photo_1.jpg also exists)
```
This is handled by the `get_unique_destination_path()` function, which keeps checking incrementing numbers until it finds a filename that isn't taken.

## 17. Limitations
- Only moves `.jpg` files from the **top level** of the source folder (subfolders are not searched).
- Only handles `.jpg` / `.JPG` extensions — other image formats like `.png` or `.jpeg` are not included by default.
- Command-line only (no graphical interface), by design, per the assignment requirements.

## 18. Future Enhancements
- Add an optional recursive mode to also search subfolders (using `os.walk()` instead of `os.listdir()`).
- Support additional image extensions (`.jpeg`, `.png`, `.gif`, etc.) via a configurable list.
- Add a "dry run" mode that shows what would be moved without actually moving anything.
- Add a confirmation prompt before moving files.
- Add command-line arguments (using `argparse`) so the tool can be run without interactive prompts.
- Generate a log file recording every move for future reference.

## 19. Learning Outcomes
Through this project, the following skills were practiced and demonstrated:
- Working with the file system in Python using `os` and `shutil`.
- Writing modular, readable code broken into small, well-named functions.
- Handling real-world edge cases (missing folders, duplicate names, permission issues).
- Using `try`/`except` blocks to write robust, crash-resistant programs.
- Designing a clean command-line user experience.
- Structuring a small project professionally (code, README, requirements, `.gitignore`) in a way that's ready to share on GitHub.

## 20. Author
**Name:** (your name here)
**Project:** Task 3 — Task Automation with Python Scripts (Internship Assignment)

---

## Testing

**Test 1 — Multiple JPG files in source folder**
Setup: Place several `.jpg` files in the source folder.
Expected: All JPG files are moved to the destination folder, and the summary shows the correct count.

**Test 2 — No JPG files in source folder**
Setup: Source folder contains only non-JPG files (or is empty).
Expected: Program prints `"No JPG files were found in the source folder."` and exits cleanly.

**Test 3 — Destination folder does not exist**
Setup: Enter a destination path that doesn't exist yet.
Expected: The program automatically creates it using `os.makedirs()` and continues.

**Test 4 — Duplicate filename in destination**
Setup: Destination folder already contains a file with the same name as one being moved (e.g., `photo.jpg`).
Expected: The incoming file is renamed automatically (e.g., `photo_1.jpg`) instead of overwriting the existing file.

**Test 5 — Invalid source path**
Setup: Enter a source folder path that does not exist.
Expected: The program displays a clear error message and exits safely without crashing.

**Test 6 — Mixed-case extensions**
Setup: Source folder contains `photo.jpg`, `image.JPG`, and `picture.Jpg`.
Expected: All three files are detected and moved, regardless of letter case.
