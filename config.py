"""
Configuration settings for the attendance system
"""

import cv2
import os
from datetime import datetime

# Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, 'data')
TRAINER_DIR = os.path.join(BASE_DIR, 'trainer')
ATTENDANCE_DIR = os.path.join(BASE_DIR, 'attendance')

# Create directories if they don't exist
for dir_path in [DATA_DIR, TRAINER_DIR, ATTENDANCE_DIR]:
    os.makedirs(dir_path, exist_ok=True)

# Face detection settings - with error handling
try:
    # Try to get the cascade path from OpenCV
    HAAR_CASCADE_PATH = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
    
    # Verify the file exists
    if not os.path.exists(HAAR_CASCADE_PATH):
        # Alternative path if the first one doesn't work
        HAAR_CASCADE_PATH = cv2.data.haarcascades + 'haarcascade_frontalface_alt2.xml'
except:
    # Fallback to a relative path if OpenCV's data path doesn't work
    HAAR_CASCADE_PATH = 'haarcascade_frontalface_default.xml'

FACE_DETECTION_SCALE_FACTOR = 1.3
FACE_DETECTION_MIN_NEIGHBORS = 5
FACE_DETECTION_MIN_SIZE = (50, 50)

# Training settings
TRAINING_IMAGES_PER_PERSON = 2  # Number of images to capture per person
CONFIDENCE_THRESHOLD = 70  # Lower = more strict (0-100). 70 is good balance

# Camera settings
CAMERA_ID = 0  # 0 for built-in webcam, 1 for external
CAMERA_WIDTH = 640
CAMERA_HEIGHT = 480

# Attendance settings
ATTENDANCE_FILE_PREFIX = 'attendance'
DATE_FORMAT = '%Y%m%d'
DATETIME_FORMAT = '%Y-%m-%d %H:%M:%S'

def get_today_attendance_file():
    """Get the attendance filename for today"""
    today = datetime.now().strftime(DATE_FORMAT)
    return os.path.join(ATTENDANCE_DIR, f'{ATTENDANCE_FILE_PREFIX}_{today}.csv')