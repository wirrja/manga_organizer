#!/usr/bin/env python3
import argparse
from pathlib import Path

def iter_archive_files(root_path: Path):
    for path in root_path.rglob('*'):
        if path.is_file() and path.suffix.lower() in ('.zip', '.rar'):
            yield path


def rename_archives_to_cbr(root_path: Path, dry_run: bool = False) -> int:
    renamed = 0
    for path in iter_archive_files(root_path):
        target = path.with_suffix('.cbr')
        if target.exists():
            print(f"Skipping existing target: {target}")
            continue
        print(f"Renaming: {path} -> {target}")
        if not dry_run:
            path.rename(target)
        renamed += 1
    return renamed


def delete_archive_files(root_path: Path, dry_run: bool = False) -> int:
    deleted = 0
    for path in iter_archive_files(root_path):
        print(f"Deleting: {path}")
        if not dry_run:
            path.unlink()
        deleted += 1
    return deleted


def main() -> None:
    parser = argparse.ArgumentParser(
        description='Recursively rename or delete .zip and .rar files under a folder.'
    )
    parser.add_argument(
        'folder',
        type=Path,
        help='Root folder where zip files will be processed.',
    )
    parser.add_argument(
        '--delete',
        action='store_true',
        help='Delete .zip files instead of renaming them to .cbr.',
    )
    parser.add_argument(
        '--dry-run',
        action='store_true',
        help='Show what would be changed without modifying files.',
    )
    args = parser.parse_args()

    root = args.folder
    if not root.exists() or not root.is_dir():
        parser.error(f'Folder does not exist or is not a directory: {root}')

    if args.delete:
        count = delete_archive_files(root, dry_run=args.dry_run)
        action = 'deleted'
    else:
        count = rename_archives_to_cbr(root, dry_run=args.dry_run)
        action = 'renamed'

    print(f'Completed. {count} file(s) {action}.')


if __name__ == '__main__':
    main()
