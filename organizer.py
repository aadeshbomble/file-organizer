import os
import shutil
from pathlib import Path

FILE_CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".pptx"],
    "Audio": [".mp3", ".wav", ".aac", ".flac"],
    "Video": [".mp4", ".mkv", ".mov", ".avi"],
    "Archives": [".zip", ".rar", ".tar", ".gz", ".7z"],
    "Code": [".py", ".js", ".html", ".css", ".cpp", ".c", ".java"],
    "Others": [],
}

def organize_folder(path):
    folder = Path(path)
    if not folder.exists():
        print(f"Folder '{path}' does not exist.")
        return

    for item in folder.iterdir():
        if item.is_file():
            moved = False
            for category, extensions in FILE_CATEGORIES.items():
                if item.suffix.lower() in extensions:
                    dest = folder / category
                    dest.mkdir(exist_ok=True)
                    shutil.move(str(item), str(dest / item.name))
                    print(f"Moved: {item.name} → {category}/")
                    moved = True
                    break
            if not moved:
                dest = folder / "Others"
                dest.mkdir(exist_ok=True)
                shutil.move(str(item), str(dest / item.name))
                print(f"Moved: {item.name} → Others/")

if __name__ == "__main__":
    import sys
    target = sys.argv[1] if len(sys.argv) > 1 else "."
    organize_folder(target)
