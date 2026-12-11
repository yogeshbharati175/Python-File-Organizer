# Simple File Automation Tool

A beginner-friendly Python project that automatically organizes files into folders based on their file extensions.

## Features

- Organizes images, documents, videos, audio and Python files.
- Moves unknown file types into an `Others` folder.
- Creates destination folders automatically.
- Avoids overwriting files with duplicate names.
- Checks whether the entered folder path exists.
- Uses Python functions, modules and exception handling.

## Requirements

- Python 3
- No extra libraries are required.

## How to run

1. Extract this project ZIP.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run:

```bash
python file_automation.py
```

5. Enter the folder path you want to organize, for example:

```text
C:\Users\YourName\Downloads
```

6. Type `y` to confirm and start organizing.

## Folder categories

| File types | Destination folder |
|---|---|
| JPG, PNG, GIF, WEBP | Images |
| PDF, DOC, DOCX, TXT | Documents |
| MP4, MKV, MOV, AVI | Videos |
| MP3, WAV, AAC | Audio |
| PY | Python_Files |
| Other extensions | Others |

## Safety note

Test the program with a sample folder containing unimportant files first. The tool moves files from the selected folder into category folders.

## Concepts used

- Python functions
- `pathlib` for folder and file paths
- `shutil` for moving files
- `if` conditions and loops
- Input validation
- Exception handling

## Author

Add your name here.
