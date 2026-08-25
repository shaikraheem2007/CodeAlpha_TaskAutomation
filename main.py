"""
JPG File Organizer
-------------------
A simple command-line tool that scans a source folder for .jpg files
(any case combination, e.g. .jpg, .JPG, .Jpg, .jPg) and moves them
into a destination folder. Handles missing folders, duplicate
filenames, and common file errors without crashing.

Author: (your name here)
"""

import os
import shutil
import time


def display_banner():
    """Print the welcome banner for the program."""
    print("=" * 50)
    print("           JPG FILE ORGANIZER")
    print("=" * 50)
    print("This tool moves all .jpg files from a source folder")
    print("into a destination folder of your choice.")
    print("=" * 50)
    print()


def get_folder_path(prompt_message):
    """
    Ask the user to enter a folder path and return it, with
    surrounding whitespace and quotes removed.
    """
    path = input(prompt_message).strip()
    # Remove any accidental surrounding quotes (common when users
    # copy paths from Windows Explorer's "Copy as path" option).
    path = path.strip('"').strip("'")
    return path


def validate_source_folder(source_path):
    """
    Check whether the given source folder exists and is a directory.
    Returns True if valid, False otherwise.
    """
    if not os.path.exists(source_path):
        print(f"ERROR: The source folder does not exist:\n  {source_path}")
        return False

    if not os.path.isdir(source_path):
        print(f"ERROR: The source path is not a folder:\n  {source_path}")
        return False

    return True


def create_destination_folder(destination_path):
    """
    Create the destination folder if it does not already exist.
    Returns True if the folder exists or was created successfully,
    False if it could not be created.
    """
    if os.path.exists(destination_path):
        if os.path.isdir(destination_path):
            return True
        else:
            print(
                f"ERROR: The destination path exists but is not a folder:"
                f"\n  {destination_path}"
            )
            return False

    try:
        os.makedirs(destination_path)
        print(f"Destination folder created:\n  {destination_path}\n")
        return True
    except PermissionError:
        print(f"ERROR: Permission denied while creating:\n  {destination_path}")
        return False
    except OSError as error:
        print(f"ERROR: Could not create destination folder: {error}")
        return False


def find_jpg_files(source_path):
    """
    Scan the source folder (non-recursively) and return a list of
    filenames that end with .jpg, regardless of case.
    """
    jpg_files = []

    try:
        all_entries = os.listdir(source_path)
    except PermissionError:
        print(f"ERROR: Permission denied while reading:\n  {source_path}")
        return jpg_files
    except OSError as error:
        print(f"ERROR: Could not read source folder: {error}")
        return jpg_files

    for entry_name in all_entries:
        full_entry_path = os.path.join(source_path, entry_name)

        # Only consider files directly inside the source folder,
        # not subfolders (no recursive search).
        if os.path.isfile(full_entry_path):
            if entry_name.lower().endswith(".jpg"):
                jpg_files.append(entry_name)

    return jpg_files


def get_unique_destination_path(destination_folder, filename):
    """
    Given a destination folder and a filename, return a full path
    that does not already exist. If the filename is already taken,
    append _1, _2, _3, etc. before the file extension.

    Example:
        photo.jpg -> photo_1.jpg -> photo_2.jpg ...
    """
    candidate_path = os.path.join(destination_folder, filename)

    if not os.path.exists(candidate_path):
        return candidate_path

    name_part, extension = os.path.splitext(filename)
    counter = 1

    while True:
        new_filename = f"{name_part}_{counter}{extension}"
        candidate_path = os.path.join(destination_folder, new_filename)
        if not os.path.exists(candidate_path):
            return candidate_path
        counter += 1


def move_jpg_files(source_folder, destination_folder, jpg_files):
    """
    Move each JPG file from the source folder to the destination
    folder. Renames files automatically if a name conflict exists.

    Returns a tuple: (moved_count, failed_count)
    """
    moved_count = 0
    failed_count = 0

    for filename in jpg_files:
        source_file_path = os.path.join(source_folder, filename)
        destination_file_path = get_unique_destination_path(
            destination_folder, filename
        )

        try:
            shutil.move(source_file_path, destination_file_path)
            moved_filename = os.path.basename(destination_file_path)

            if moved_filename != filename:
                print(f"Moved: {filename}  ->  {moved_filename} (renamed, duplicate found)")
            else:
                print(f"Moved: {filename}")

            moved_count += 1

        except PermissionError:
            print(f"FAILED (permission denied): {filename}")
            failed_count += 1
        except FileNotFoundError:
            print(f"FAILED (file not found, may have been moved/deleted): {filename}")
            failed_count += 1
        except shutil.Error as error:
            print(f"FAILED (shutil error): {filename} -> {error}")
            failed_count += 1
        except OSError as error:
            print(f"FAILED (OS error): {filename} -> {error}")
            failed_count += 1

    return moved_count, failed_count


def display_summary(source_folder, destination_folder, found_count,
                     moved_count, failed_count, elapsed_seconds):
    """Print a clean final summary of the operation."""
    print()
    print("=" * 50)
    print("TASK COMPLETED")
    print("=" * 50)
    print(f"Source Folder      : {source_folder}")
    print(f"Destination Folder : {destination_folder}")
    print(f"JPG Files Found    : {found_count}")
    print(f"Files Moved        : {moved_count}")
    print(f"Files Failed       : {failed_count}")
    print(f"Time Taken         : {elapsed_seconds:.2f} seconds")
    print("=" * 50)


def main():
    """Main program flow."""
    display_banner()

    source_folder = get_folder_path("Enter source folder path: ")

    if not validate_source_folder(source_folder):
        print("\nProgram stopped because the source folder is invalid.")
        return

    destination_folder = get_folder_path("Enter destination folder path: ")

    if not create_destination_folder(destination_folder):
        print("\nProgram stopped because the destination folder could not be created.")
        return

    print(f"\nScanning for JPG files in:\n  {source_folder}\n")
    jpg_files = find_jpg_files(source_folder)
    found_count = len(jpg_files)

    if found_count == 0:
        print("No JPG files were found in the source folder.")
        return

    print(f"Found {found_count} JPG file(s). Starting move...\n")

    start_time = time.time()
    moved_count, failed_count = move_jpg_files(
        source_folder, destination_folder, jpg_files
    )
    elapsed_seconds = time.time() - start_time

    display_summary(
        source_folder,
        destination_folder,
        found_count,
        moved_count,
        failed_count,
        elapsed_seconds,
    )


if __name__ == "__main__":
    main()
