import os
import cv2
import argparse
import subprocess
import numpy as np
from typing import Tuple
from tqdm import tqdm

from config import BASE_DIR, VIDEOS_DIR, IMAGES_DIR
from utils import list_files, clear_directory


def convert_to_mp4(video_path: str) -> str:
    ext = os.path.splitext(video_path)[1].lower()
    if ext == ".mp4":
        return video_path  # Already mp4, assume okay

    temp_output_path = os.path.splitext(video_path)[0] + "_converted.mp4"

    cmd = [
        "ffmpeg", "-y", "-i", video_path,
        "-c:v", "libx264", "-preset", "fast", "-crf", "23",
        "-c:a", "aac", temp_output_path
    ]
    try:
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.STDOUT)
        os.remove(video_path)  # Remove original
        final_output_path = os.path.splitext(video_path)[0] + ".mp4"
        os.rename(temp_output_path, final_output_path)  # Rename converted to original name
        return final_output_path
    except subprocess.CalledProcessError:
        print(f"[Error] Failed to convert {video_path}")
        return video_path  # Fallback to original if conversion fails


def extract_video(video_path: str, output_dir: str, mode: str = "first", num_frames: int = 1) -> str:
    video_path = convert_to_mp4(video_path)
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        print(f"[Error] Could not open video: {os.path.relpath(video_path, BASE_DIR)}")
        return os.path.basename(video_path)

    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

    os.makedirs(output_dir, exist_ok=True)
    base_name = os.path.splitext(os.path.basename(video_path))[0]

    if mode == "first":
        indices = np.array([0])
    elif mode == "uniform":
        if num_frames >= total_frames:
            indices = np.arange(total_frames)
        else:
            indices = np.linspace(0, total_frames - 1, num_frames, dtype=int)
    else:
        print(f"[Error] Invalid mode: {mode}")
        cap.release()
        return os.path.basename(video_path)

    for idx in np.unique(indices):
        cap.set(cv2.CAP_PROP_POS_FRAMES, int(idx))
        ret, frame = cap.read()
        if not ret:
            print(f"[Warning] Failed to read frame {idx} from {os.path.basename(video_path)}")
            continue
        frame_path = os.path.join(output_dir, f"{base_name}_{idx}.jpg")
        cv2.imwrite(frame_path, frame)

    cap.release()
    return os.path.basename(video_path)


def extract_videos(src: str, dest: str, mode: str, num_frames: int) -> Tuple[int, int]:
    video_entries = list_files(src, include_subdir=True)
    if not video_entries:
        print(f"[Warning] No videos found in: {os.path.relpath(src, BASE_DIR)}")
        return 0, 0

    success_count = 0
    print(f"[Info] Starting extraction...")
    for file, subdir in tqdm(video_entries, desc="Processing videos"):
        video_path = os.path.join(src, subdir, file)
        output_dir = os.path.join(dest, subdir)
        result = extract_video(video_path, output_dir, mode, num_frames)
        if result:
            success_count += 1

    return success_count, len(video_entries)


def parse_args():
    parser = argparse.ArgumentParser(description="Extract frames from videos into class folders.")
    parser.add_argument("--src", type=str, default=VIDEOS_DIR, help="Directory with class folders of videos.")
    parser.add_argument("--dest", type=str, default=IMAGES_DIR, help="Directory to store extracted frames.")
    parser.add_argument("--clear", default=True, action=argparse.BooleanOptionalAction, help="Clear image output folder before extraction.")
    parser.add_argument("--mode", choices=["first", "uniform"], default="first", help="Frame extraction mode.")
    parser.add_argument("--num_frames", type=int, default=1, help="Number of frames (for 'uniform' mode).")

    args = parser.parse_args()

    check = input(f"[Warning] This will extract frames from videos in {os.path.relpath(args.src, BASE_DIR)}. Continue? (y/n): ").lower()
    if check != 'y':
        print("[Info] Operation cancelled.")
        return

    if args.clear and os.path.exists(args.dest) and os.listdir(args.dest):
        print(f"[Info] Clearing existing images in: {os.path.relpath(args.dest, BASE_DIR)}")
        clear_directory(args.dest, keep_subdirs=True)

    return args


def main():
    args = parse_args()
    if args is None:
        return
    
    success_count, count = extract_videos(args.src, args.dest, args.mode, args.num_frames)
    print(f"[Info] Extracted frames from {success_count}/{count} videos to: {os.path.relpath(args.dest, BASE_DIR)}")


if __name__ == "__main__":
    main()
