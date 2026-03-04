"""
Face detection and recognition utilities
"""

import cv2
import os
import numpy as np
from PIL import Image
import config

class FaceUtils:
    def __init__(self):
        self.face_detector = cv2.CascadeClassifier(config.HAAR_CASCADE_PATH)
        self.recognizer = None
        
    def detect_faces(self, image):
        """Detect faces in an image"""
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        faces = self.face_detector.detectMultiScale(
            gray,
            scaleFactor=config.FACE_DETECTION_SCALE_FACTOR,
            minNeighbors=config.FACE_DETECTION_MIN_NEIGHBORS,
            minSize=config.FACE_DETECTION_MIN_SIZE
        )
        return faces, gray
    
    def load_recognizer(self):
        """Load the trained recognizer"""
        trainer_path = os.path.join(config.TRAINER_DIR, 'trainer.yml')
        if os.path.exists(trainer_path):
            self.recognizer = cv2.face.LBPHFaceRecognizer_create()
            self.recognizer.read(trainer_path)
            return True
        return False
    
    def get_training_data(self):
        """Load training images and prepare them for training"""
        faces = []
        ids = []
        name_to_id = {}
        current_id = 0
        
        # Walk through data directory
        for person_name in os.listdir(config.DATA_DIR):
            person_path = os.path.join(config.DATA_DIR, person_name)
            if not os.path.isdir(person_path):
                continue
                
            # Assign ID to this person
            if person_name not in name_to_id:
                name_to_id[person_name] = current_id
                current_id += 1
            
            # Process each image
            for image_name in os.listdir(person_path):
                if image_name.lower().endswith(('.png', '.jpg', '.jpeg')):
                    image_path = os.path.join(person_path, image_name)
                    
                    # Convert to grayscale
                    pil_image = Image.open(image_path).convert('L')
                    image_array = np.array(pil_image, 'uint8')
                    
                    # Detect face in the image
                    faces_detected = self.face_detector.detectMultiScale(image_array)
                    
                    for (x, y, w, h) in faces_detected:
                        faces.append(image_array[y:y+h, x:x+w])
                        ids.append(name_to_id[person_name])
        
        return faces, np.array(ids), name_to_id

import csv
import os
from datetime import datetime
import config

class AttendanceUtils:
    @staticmethod
    def mark_attendance(name):
        """Mark attendance for a person"""
        filename = config.get_today_attendance_file()
        current_time = datetime.now().strftime(config.DATETIME_FORMAT)
        
        # Write to CSV
        with open(filename, 'a', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow([name, current_time])
        
        return current_time
    
    @staticmethod
    def get_today_attendance():
        """Get today's attendance records"""
        filename = config.get_today_attendance_file()
        records = []
        
        if os.path.exists(filename):
            with open(filename, 'r', encoding='utf-8') as f:
                reader = csv.reader(f)
                for row in reader:
                    if len(row) >= 2:
                        records.append({'name': row[0], 'time': row[1]})
        
        return records
    
    @staticmethod
    def get_attendance_by_date(date_str):
        """Get attendance for a specific date (YYYYMMDD format)"""
        filename = os.path.join(config.ATTENDANCE_DIR, f'{config.ATTENDANCE_FILE_PREFIX}_{date_str}.csv')
        records = []
        
        if os.path.exists(filename):
            with open(filename, 'r', encoding='utf-8') as f:
                reader = csv.reader(f)
                for row in reader:
                    if len(row) >= 2:
                        records.append({'name': row[0], 'time': row[1]})
        
        return records
    
    @staticmethod
    def get_all_attendance_files():
        """Get list of all attendance files"""
        files = []
        for f in os.listdir(config.ATTENDANCE_DIR):
            if f.startswith(config.ATTENDANCE_FILE_PREFIX) and f.endswith('.csv'):
                files.append(f)
        return sorted(files)