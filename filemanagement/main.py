#!/usr/bin/env python3
"""
main.py
Python File Management & Data Processing Utility
Implements TASK1 - TASK6 from the assignment.
Uses: os, sys, shutil, datetime, json, csv
"""

import os
import sys
import shutil
from datetime import datetime, date
import traceback

# ---------- Configuration ----------
BASE_FOLDER_NAME = "StudentFiles"
LOG_FILENAME = "activity_log.txt"

# ---------- Helpers ----------
def now_ts():
    return datetime.now()

def now_ts_str(fmt="%Y-%m-%d%H:%M:%S"):
    return now_ts().strftime(fmt)

def log_message(base_folder, message):
    """Append a timestamped message to activity_log.txt inside base_folder."""
    try:
        log_path = os.path.join(base_folder, LOG_FILENAME)
        ts = now_ts_str()
        with open(log_path, "a", encoding="utf-8") as f:
            f.write(f"[{ts}]{message}\n")
    except Exception as e:
        # If logging fails, print a warning (do not crash)
        print("Warning: Failed to write to log file:", e)

# ---------- TASK1: Project Initialization ----------
def ensure_base_folder():
    """
    a) Check whether StudentFiles exists
    b) If not, create it.
    c) Display the absolute path once created (or if exists).
    d) On failure, exit with sys.exit()
    """
    try:
        cwd = os.getcwd()
        base_path = os.path.join(cwd, BASE_FOLDER_NAME)
        if not os.path.exists(base_path):
            os.mkdir(base_path)
            print(f"Created folder: {os.path.abspath(base_path)}")
        else:
            print(f"Folder already exists: {os.path.abspath(base_path)}")
        return base_path
    except Exception as e:
        # Terminate gracefully per instructions
        print("Error: Failed to create or access the StudentFiles folder.")
        print("Details:", e)
        sys.exit(1)

# ---------- TASK2: File Creation and Writing ----------
def create_student_file(base_folder):
    """
    a) Generate filename using today's date: records_YYYY-MM-DD.txt
    b) Prompt user for five student names and write one per line
    c) Save inside StudentFiles
    d) After writing display success message incl. file name & creation time
    """
    try:
        date_str = date.today().isoformat()  # e.g., 2025-10-31
        filename = f"records_{date_str}.txt"
        file_path = os.path.join(base_folder, filename)

        print("\nEnter five student names (press Enter after each):")
        students = []
        for i in range(5):
            name = input(f" Student {i+1}: ").strip()
            if not name:
                name = f"Student_{i+1}"  # fallback default
            students.append(name)

        with open(file_path, "w", encoding="utf-8") as f:
            for name in students:
                f.write(name + "\n")

        creation_time = now_ts().strftime("%Y-%m-%d %H:%M:%S")
        print(f"\nSuccess: {filename} created at {creation_time}")
        return filename, file_path
    except Exception as e:
        err = f"Failed to create/write student file: {e}"
        print(err)
        log_message(base_folder, "ERROR: " + err)
        # Do not exit here — allow user to continue if possible
        return None, None

# ---------- TASK3: Reading and File Information ----------
def read_and_report(file_path):
    """
    a) Read and display contents
    b) Display file size in bytes
    c) Display last modified date
    """
    if not file_path or not os.path.exists(file_path):
        print("No file to read.")
        return

    try:
        print("\n--- File contents ---")
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()
            print(content.strip() if content else "(empty file)")

        size = os.path.getsize(file_path)
        mtime = os.path.getmtime(file_path)
        last_modified = datetime.fromtimestamp(mtime).strftime("%Y-%m-%d %H:%M:%S")
        print(f"File size: {size} bytes")
        print(f"Last modified: {last_modified}")
    except Exception as e:
        err = f"Failed to read/report file info: {e}"
        print(err)
        # Logging
        base_folder = os.path.dirname(file_path)
        log_message(base_folder, "ERROR: " + err)

# ---------- TASK4: Backup and Archiving ----------
def backup_and_archive(base_folder, filename, file_path):
    """
    a) Create backup copy: backup_records_YYYY-MM-DD.txt
    b) Create Archive subfolder if not exists
    c) Move backup into Archive
    d) List files in Archive
    """
    if not file_path or not os.path.exists(file_path):
        print("No file to backup.")
        return None

    try:
        date_str = date.today().isoformat()
        backup_name = f"backup_{filename}"
        backup_path = os.path.join(base_folder, backup_name)

        # copy
        shutil.copy(file_path, backup_path)
        print(f"Backup created: {backup_name}")

        # ensure Archive subfolder
        archive_folder = os.path.join(base_folder, "Archive")
        if not os.path.exists(archive_folder):
            os.mkdir(archive_folder)
            print(f"Created Archive folder: {archive_folder}")

        # move backup into archive
        moved_path = shutil.move(backup_path, os.path.join(archive_folder, backup_name))
        print(f"Moved backup to Archive: {moved_path}")

        # list archive contents
        archive_files = os.listdir(archive_folder)
        print("\nFiles in Archive:")
        for f in archive_files:
            print(" -", f)

        # Log success
        log_message(base_folder, f"{filename} created and archived successfully.")
        return archive_folder
    except Exception as e:
        err = f"Backup/archive failed: {e}\n{traceback.format_exc()}"
        print(err)
        log_message(base_folder, "ERROR: " + err)
        return None

# ---------- TASK5: Logging system ----------
# Logging helper 'log_message' implemented above.
# Task 5 also asks to record errors — we log errors where exceptions occur.

# ---------- TASK6: Advanced File Operations (Deletion) ----------
def ask_and_delete(base_folder):
    """
    a) Ask user if they'd like to delete a file.
    b) If Yes, ask filename and delete with os.remove()
    c) Log deletion in activity_log.txt with timestamp
    d) Display remaining files in folder
    """
    try:
        response = input("\nWould you like to delete a file from StudentFiles? (Yes/No): ").strip()
        if response.lower() == "yes":
            fn = input("Enter the exact file name to delete (e.g., records_2025-10-31.txt): ").strip()
            target_path = os.path.join(base_folder, fn)
            if os.path.exists(target_path) and os.path.isfile(target_path):
                os.remove(target_path)
                print(f"Deleted file: {fn}")
                log_message(base_folder, f"{fn} deleted.")
            else:
                print("File not found or is not a regular file.")
                log_message(base_folder, f"Attempted deletion failed: {fn} not found.")
        else:
            print("Skipping deletion step.")

        # Display remaining files in StudentFiles (not recursive)
        print("\nRemaining files/folders in StudentFiles:")
        for entry in os.listdir(base_folder):
            print(" -", entry)
    except Exception as e:
        err = f"Deletion step failed: {e}"
        print(err)
        log_message(base_folder, "ERROR: " + err)

# ---------- Main Program ----------
def main():
    print("=== Python File Management & Data Processing Utility ===")
    base_folder = ensure_base_folder()

    # TASK2
    filename, file_path = create_student_file(base_folder)

    # TASK3
    read_and_report(file_path)

    # TASK4
    archive_folder = backup_and_archive(base_folder, filename, file_path)

    # TASK6
    ask_and_delete(base_folder)

    print("\nProgram finished. Check the activity_log.txt inside StudentFiles for run history.")

if __name__ == "__main__":
    main()
