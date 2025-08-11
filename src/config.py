import os

# Performance
MAX_WORKERS = os.cpu_count()
DEFAULT_WORKERS = min(MAX_WORKERS, 8)

# Directory
SRC_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.dirname(SRC_DIR)
DATA_DIR = os.path.join(BASE_DIR, "data")
VIDEOS_DIR = os.path.join(DATA_DIR, "videos")
BACKUP_DIR = os.path.join(DATA_DIR, "backup")
IMAGES_DIR = os.path.join(DATA_DIR, "images")
PLATE_DETECTION_DIR = os.path.join(DATA_DIR, "plate_detection")
RUNS_DIR = os.path.join(BASE_DIR, "runs")

# Extensions
DEFAULT_VIDEO_EXTENSIONS = (".mp4", ".mov", ".avi", ".mkv")

# Paths
DEFAULT_MAPPING_PATH = os.path.join(DATA_DIR, "filename_mapping.csv")
