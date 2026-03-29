# File Type Identifier

A Python utility that identifies file types using magic numbers (file signatures) instead of relying on file extensions. This tool is useful for security analysis, file validation, and digital forensics.

## Features

- **Magic Number Detection**: Identifies files by their binary signatures
- **ZIP-based Office Formats**: Correctly distinguishes between DOCX, XLSX, PPTX
- **Recursive Folder Scanning**: Scan entire directory structures
- **Color-coded Output**: Easy-to-read table format with highlighted unknown types
- **Extensible Database**: Uses `magic_numbers.json` for flexible type definitions

## Prerequisites

- Python 3.x
- `magic_numbers.json` file in the same directory

## Project Structure

```
tool1/
├── identify_files.py       # Main identification module
├── magic_numbers.json      # Database of file signatures (hex format)
├── README.md              # Documentation
└── test_files/
    └── abc.xyz           # Sample test file
```

## Usage

### Basic File Identification

```python
from identify_files import identify_file

result = identify_file("path/to/file")
print(result)  # Output: "PNG Image" or "Unknown file type"
```

### Scan a Folder

```python
from identify_files import scan_folder, print_table

results = scan_folder("path/to/folder")
print_table(results)  # Display formatted results
```

### Command Line Usage

```bash
python identify_files.py
```

## How It Works

1. **Magic Number Lookup**: Reads the first N bytes of a file
2. **Database Matching**: Compares against known file signatures
3. **Specialized Handling**: For ZIP files, checks internal structure for Office formats
4. **Result Display**: Returns file type and displays in formatted table

## Supported File Types

- Documents: DOCX, XLSX, PPTX, PDF
- Images: PNG, JPEG, GIF, BMP
- Archives: ZIP, RAR, 7Z, TAR, GZ
- Audio/Video: MP3, MOV, AVI, WAV
- Executables: EXE, DLL
- And more defined in `magic_numbers.json`

## Error Handling

- Missing `magic_numbers.json`: Shows friendly error and exits
- Invalid file paths: Returns error message instead of crashing
- Unknown types: Highlighted in yellow in table output

## Data Files

- **magic_numbers.json**: Contains hex signatures for file type identification
  - Format: `{"FILE_TYPE": "hex_signature"}`
  - Example: `{"PNG Image": "89504e47"}`

## Limitations

- Requires accurate magic numbers database
- May not work with corrupted file headers
- Unknown types are not identified (reported as "Unknown file type")

## License

Internal Use - Cybersecurity Project
