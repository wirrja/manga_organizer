#!/usr/bin/env python3

import sys
import os
import shutil
from pathlib import Path

def error(message):
    print(f"\033[31m> [ERROR] {message}\033[0m")
    input("Press Enter to continue...")
    sys.exit(1)

def main():
    if len(sys.argv) < 2:
        error("No input folder found. Drag the folder you want to organise onto this script.")
    elif len(sys.argv) > 2:
        error("Too many arguments. Only drag a single folder onto this script that contains subfolders.")

    directory_path = Path(sys.argv[1])
    total_i = 1
    chapter = 1

    destination_path = Path("Organised Volume")
    destination_path.mkdir(exist_ok=True)

    for sub_dir in directory_path.iterdir():
        if sub_dir.is_dir():
            chapter_i = 1
            for entry in sub_dir.iterdir():
                if entry.is_file():
                    extension = entry.suffix
                    new_name = f"Ch{chapter}-{chapter_i} ({total_i}){extension}"
                    new_path = destination_path / new_name
                    shutil.copy(entry, new_path)
                    chapter_i += 1
                    total_i += 1
            chapter += 1

if __name__ == "__main__":
    main()