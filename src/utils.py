import os
import shutil
from typing import Tuple, List
from config import DEFAULT_VIDEO_EXTENSIONS


def list_files(dir: str, extensions: Tuple[str, ...] = DEFAULT_VIDEO_EXTENSIONS, include_subdir: bool = True) -> List[str]:
    """
    Recursively get files and their class-relative subdirectories.
    """
    video_paths = []
    for root, _, files in os.walk(dir):
        rel_root = os.path.relpath(root, dir)
        rel_root = "" if rel_root == "." else rel_root  # Normalize root path
        for file in files:
            if file.lower().endswith(extensions):
                if include_subdir:
                    video_paths.append((file, rel_root))
                else:
                    video_paths.append(file)
    return video_paths


def clear_directory(dir: str, keep_subdirs: bool = False) -> None:
    """
    Clears all files in the specified directory.
    """
    for filename in os.listdir(dir):
        path = os.path.join(dir, filename)
        try:
            if os.path.isfile(path):
                os.remove(path)
            elif os.path.isdir(path) and not keep_subdirs:
                shutil.rmtree(path)
        except Exception as e:
            print(f"[Error] Failed to delete {path}. Reason: {e}")
