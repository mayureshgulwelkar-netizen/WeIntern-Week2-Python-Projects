
import argparse
import logging
import shutil
from pathlib import Path

CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".ppt", ".pptx"],
    "Videos": [".mp4", ".mkv", ".mov", ".avi"],
    "Music": [".mp3", ".wav", ".aac", ".flac"],
    "Code": [".py", ".js", ".html", ".css", ".java", ".cpp", ".c"]
}

def get_category(extension):
    for category, extensions in CATEGORIES.items():
        if extension.lower() in extensions:
            return category
    return "Others"

def get_unique_path(path):
    if not path.exists():
        return path

    counter = 1
    while True:
        new_path = path.with_name(
            f"{path.stem}_{counter}{path.suffix}"
        )
        if not new_path.exists():
            return new_path
        counter += 1

def organize_files(source, dry_run=False):
    source = Path(source).expanduser().resolve()

    if not source.exists() or not source.is_dir():
        print("Error: Source folder does not exist.")
        return

    moved = 0
    skipped = 0

    if not dry_run:
        logging.basicConfig(
            filename=str(source / "organizer.log"),
            level=logging.INFO,
            format="%(asctime)s - %(message)s",
            force=True
        )

    print("\n--- FILE ORGANIZER ---")

    for item in source.iterdir():
        if item.is_dir() or item.name.startswith("."):
            skipped += 1
            continue

        if item.name == "organizer.log":
            skipped += 1
            continue

        category = get_category(item.suffix)
        target_folder = source / category
        target_path = get_unique_path(target_folder / item.name)

        if dry_run:
            print(f"[DRY RUN] {item.name} -> {category}/{target_path.name}")
        else:
            target_folder.mkdir(exist_ok=True)
            shutil.move(str(item), str(target_path))
            logging.info("Moved %s to %s", item.name, target_path)
            print(f"Moved: {item.name} -> {category}/{target_path.name}")

        moved += 1

    print("\n--- SUMMARY ---")
    print("Files processed:", moved)
    print("Items skipped:", skipped)

    if dry_run:
        print("Dry run completed. No files moved.")
    else:
        print("Log saved:", source / "organizer.log")

def main():
    parser = argparse.ArgumentParser(
        description="Organize files by extension."
    )
    parser.add_argument("source", help="Folder to organize")
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview without moving files"
    )

    args = parser.parse_args()
    organize_files(args.source, args.dry_run)

if __name__ == "__main__":
    main()
