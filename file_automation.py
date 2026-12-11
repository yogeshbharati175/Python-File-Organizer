"""Simple File Automation Tool
Organizes files in one folder into folders based on file type.
"""

from pathlib import Path
import shutil

FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp"],
    "Documents": [".pdf", ".doc", ".docx", ".txt"],
    "Videos": [".mp4", ".mkv", ".mov", ".avi"],
    "Audio": [".mp3", ".wav", ".aac"],
    "Python_Files": [".py"],
}


def get_folder_name(file_path):
    """Return the destination folder for a file."""
    extension = file_path.suffix.lower()

    for folder_name, extensions in FILE_TYPES.items():
        if extension in extensions:
            return folder_name

    return "Others"


def get_unique_path(destination):
    """Create a new filename if a file with the same name already exists."""
    if not destination.exists():
        return destination

    count = 1
    while True:
        new_name = f"{destination.stem}_{count}{destination.suffix}"
        new_path = destination.with_name(new_name)

        if not new_path.exists():
            return new_path

        count += 1


def organize_files(folder_path):
    """Move files into folders based on their extensions."""
    folder = Path(folder_path).expanduser()

    if not folder.exists():
        print("Error: Folder does not exist.")
        return

    if not folder.is_dir():
        print("Error: The path is not a folder.")
        return

    moved_count = 0

    for file_path in folder.iterdir():
        if not file_path.is_file():
            continue

        folder_name = get_folder_name(file_path)
        destination_folder = folder / folder_name
        destination_folder.mkdir(exist_ok=True)

        destination = get_unique_path(destination_folder / file_path.name)

        try:
            shutil.move(str(file_path), str(destination))
            print(f"Moved: {file_path.name} -> {folder_name}")
            moved_count += 1
        except OSError as error:
            print(f"Could not move {file_path.name}: {error}")

    print(f"\nFinished! Total files moved: {moved_count}")


def main():
    print("=" * 40)
    print("       SIMPLE FILE AUTOMATION TOOL")
    print("=" * 40)

    folder_path = input("Enter the folder path to organize: ").strip().strip('"')

    if not folder_path:
        print("Please enter a folder path.")
        return

    confirm = input("This will move files. Continue? (y/n): ").strip().lower()

    if confirm == "y":
        organize_files(folder_path)
    else:
        print("Operation cancelled.")


if __name__ == "__main__":
    main()
