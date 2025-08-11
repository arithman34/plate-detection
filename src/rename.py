import os
import csv
import re
import argparse
from typing import List, Tuple

from config import BASE_DIR, DEFAULT_MAPPING_PATH, VIDEOS_DIR
from utils import list_files


def rename_videos_by_class(root_dir: str) -> List[Tuple[str, str, str]]:
    """
    Renames video files inside each class folder to a consistent format.
    """
    mapping = []

    for class_dir in os.listdir(root_dir):
        class_path = os.path.join(root_dir, class_dir)
        if not os.path.isdir(class_path):
            continue

        # Collect all used numbers already in the format class_dir_<number>
        used_numbers = set()
        for fname in os.listdir(class_path):
            match = re.match(rf"^{re.escape(class_dir)}_(\d+)\..+$", fname)
            if match:
                used_numbers.add(int(match.group(1)))

        # Only process files not already in correct format
        original_names = [
            fname for fname in list_files(class_path, include_subdir=False)
            if not re.match(rf"^{re.escape(class_dir)}_(\d+)\..+$", fname)
        ]

        new_number = 1
        for original_name in original_names:
            original_path = os.path.join(class_path, original_name)
            _, ext = os.path.splitext(original_name)

            # Find the next available number
            while new_number in used_numbers:
                new_number += 1

            new_name = f"{class_dir}_{new_number}{ext.lower()}"
            new_path = os.path.join(class_path, new_name)

            # Rename the file
            os.rename(original_path, new_path)
            mapping.append((class_dir, original_name, new_name))
            used_numbers.add(new_number)

    return mapping


def write_mapping_to_csv(mapping: List[Tuple[str, str, str]], csv_path: str) -> None:
    """
    Appends the filename mapping to a CSV file with class_name, original_name, new_name.
    """
    os.makedirs(os.path.dirname(csv_path), exist_ok=True)

    with open(csv_path, mode="w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["class_name", "original_name", "new_name"])
        writer.writerows(mapping)


def parse_args():
    parser = argparse.ArgumentParser(description="Rename videos by class and record mapping to CSV.")
    parser.add_argument("--raw_dir", type=str, default=VIDEOS_DIR, help="Root directory containing class sub-folders with videos.")
    parser.add_argument("--csv_path", type=str, default=DEFAULT_MAPPING_PATH, help="Output path for the filename mapping CSV.")

    args = parser.parse_args()

    check = input(f"[Warning] This will rename videos in {os.path.relpath(args.raw_dir, BASE_DIR)}. Continue? (y/n): ").lower()
    if check != 'y':
        print("[Info] Operation cancelled.")
        return

    return args


def main():
    args = parse_args()
    if args is None:
        return

    mapping = rename_videos_by_class(root_dir=args.raw_dir)
    write_mapping_to_csv(mapping, csv_path=args.csv_path)
    
    print(f"[Info] Renamed {len(mapping)} videos in {os.path.relpath(args.raw_dir, BASE_DIR)} and saved mapping to {os.path.relpath(args.csv_path, BASE_DIR)}")


if __name__ == "__main__":
    main()
