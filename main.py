import os
import shutil

CATEGORIES = {
    "photo": {
        ".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff", ".tif", ".webp", ".heic", ".heif",
        ".raw", ".cr2", ".nef", ".arw", ".dng", ".raf", ".sr2"
    },
    "video": {
        ".mp4", ".m4v", ".mov", ".mkv", ".avi", ".wmv", ".flv", ".webm", ".mpeg", ".mpg",
        ".3gp", ".ts", ".m2ts"
    },
    "music": {
        ".mp3", ".wav", ".flac", ".aac", ".m4a", ".ogg", ".opus", ".wma", ".alac", ".aiff", ".aif"
    },
    "docs": {
        ".pdf", ".txt", ".rtf", ".md",
        ".doc", ".docx", ".odt",
        ".xls", ".xlsx", ".ods", ".csv",
        ".ppt", ".pptx", ".odp",
        ".epub", ".mobi", ".djvu"
    },
    "archives": {
        ".zip", ".rar", ".7z", ".tar", ".gz", ".bz2", ".xz"
    },
    "code": {
        ".py", ".js", ".ts", ".java", ".c", ".cpp", ".h", ".hpp", ".cs", ".go", ".rs",
        ".php", ".rb", ".html", ".css", ".json", ".xml", ".yml", ".yaml", ".sql", ".sh"
    },
    "executables": {
        ".exe", ".msi", ".apk", ".dmg", ".pkg", ".deb", ".rpm", ".appimage"
    }
}

SKIP_FOLDERS = set(CATEGORIES.keys()) | {"other"}

def safe_move(src, dst_dir):
    """Move file, avoiding name conflicts"""
    os.makedirs(dst_dir, exist_ok=True)
    name, ext = os.path.splitext(os.path.basename(src))
    dst = os.path.join(dst_dir, name + ext)

    if not os.path.exists(dst):
        shutil.move(src, dst)
        return

    i = 1
    while True:
        new_dst = os.path.join(dst_dir, f"{name}_{i}{ext}")
        if not os.path.exists(new_dst):
            shutil.move(src, new_dst)
            return
        i += 1

def pick_category(ext):
    for category, extensions in CATEGORIES.items():
        if ext in extensions:
            return category
    return "other"

def sort_files(folder_path):
    folder_path = os.path.abspath(folder_path)

    # Create category folders
    for folder in list(CATEGORIES.keys()) + ["other"]:
        os.makedirs(os.path.join(folder_path, folder), exist_ok=True)

    for item in os.listdir(folder_path):
        src_path = os.path.join(folder_path, item)

        if os.path.isdir(src_path) or not os.path.isfile(src_path):
            continue

        ext = os.path.splitext(item)[1].lower()
        category = pick_category(ext)

        dst_dir = os.path.join(folder_path, category)
        safe_move(src_path, dst_dir)

if __name__ == "__main__":
    folder = input("Enter the path to the folder: ").strip().strip('"')
    sort_files(folder)
    print("Done!")