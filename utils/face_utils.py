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