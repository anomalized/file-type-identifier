import os
import json
import sys
from zipfile import ZipFile

# ---- ANSI color codes ----
GREEN = "\033[92m"
YELLOW = "\033[93m"
RESET = "\033[0m"

# ---- Load magic numbers database ----
try:
    with open("magic_numbers.json", "r") as f:
        magic_db = json.load(f)
except FileNotFoundError:
    print("Error: magic_numbers.json not found in the current directory.")
    sys.exit(1)

# Convert hex strings to bytes
magic_db_bytes = {ftype: bytes.fromhex(h) for ftype, h in magic_db.items()}
magic_db_bytes = dict(sorted(magic_db_bytes.items(), key=lambda x: len(x[1]), reverse=True))

# ---- Functions ----
def identify_file(filepath, max_read=64):
    """Identify file type using magic numbers and handle ZIP-based office formats."""
    if not os.path.isfile(filepath):
        return f"Error: {filepath} is not a valid file."

    try:
        max_magic_len = max(len(magic) for magic in magic_db_bytes.values())
        to_read = min(max_magic_len, max_read)
        with open(filepath, "rb") as f:
            file_start = f.read(to_read)
    except Exception as e:
        return f"Error opening file: {e}"

    for filetype, magic in magic_db_bytes.items():
        if file_start.startswith(magic):
            if filetype == "ZIP Archive":
                zip_based = check_zip_based_types(filepath)
                return zip_based if zip_based else "ZIP Archive"
            return filetype
    return "Unknown file type"

def check_zip_based_types(filepath):
    """Detect DOCX/XLSX/PPTX inside ZIP archives."""
    try:
        with ZipFile(filepath, 'r') as z:
            namelist = z.namelist()
            if any("word/document.xml" in name for name in namelist):
                return "DOCX Document"
            if any("xl/workbook.xml" in name for name in namelist):
                return "XLSX Spreadsheet"
            if any("ppt/presentation.xml" in name for name in namelist):
                return "PPTX Presentation"
    except:
        return None

def scan_folder(folder_path):
    """Scan all files in a folder recursively."""
    results = {}
    if not os.path.isdir(folder_path):
        print(f"Error: {folder_path} is not a valid folder.")
        return results

    for root, _, files in os.walk(folder_path):
        for file in files:
            full_path = os.path.join(root, file)
            results[full_path] = identify_file(full_path)
    return results

def print_table(results):
    """Print results in a neat, color-coded table using filenames."""
    if not results:
        print("No files found to scan.")
        return

    # Extract filenames
    filenames = [os.path.basename(path) for path in results.keys()]
    file_types = list(results.values())

    # Column widths
    max_name_len = min(max(len(name) for name in filenames), 40)
    max_type_len = min(max(len(ftype) for ftype in file_types), 30)

    # Table header
    print("-" * (max_name_len + max_type_len + 7))
    print(f"| {'File Name'.ljust(max_name_len)} | {'Detected Type'.ljust(max_type_len)} |")
    print("-" * (max_name_len + max_type_len + 7))

    # Table rows with color
    unknown_count = 0
    for path, ftype in results.items():
        filename = os.path.basename(path)
        display_name = filename if len(filename) <= max_name_len else "..." + filename[-(max_name_len-3):]

        if ftype == "Unknown file type":
            color = YELLOW
            unknown_count += 1
        else:
            color = GREEN

        print(f"| {display_name.ljust(max_name_len)} | {color}{ftype.ljust(max_type_len)}{RESET} |")

    # Footer
    print("-" * (max_name_len + max_type_len + 7))
    print(f"Total files scanned: {len(results)}")
    print(f"Unknown files: {unknown_count}")

# ---- Main Execution ----
if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] in ("-f", "--file"):
        if len(sys.argv) < 3:
            print("Usage: python identify_files.py -f <file_path>")
            sys.exit(1)
        file_path = os.path.abspath(sys.argv[2])
        results = {file_path: identify_file(file_path)}
        print_table(results)

    else:
        folder = input("Enter folder path to scan: ").strip()
        folder = os.path.abspath(folder)
        results = scan_folder(folder)
        print_table(results)
