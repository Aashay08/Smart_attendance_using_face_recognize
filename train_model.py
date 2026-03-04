"""
Script 2: Train the face recognition model
"""

import cv2
import numpy as np
import os
import pickle
from utils.face_utils import FaceUtils
import config

def train_model():
    """Train the LBPH face recognizer"""
    
    print("🧠 Starting face recognition training...")
    
    # Initialize face utils
    face_utils = FaceUtils()
    
    # Get training data
    print("📂 Loading training images...")
    faces, ids, name_to_id = face_utils.get_training_data()
    
    if len(faces) == 0:
        print("❌ No training data found!")
        print("Please run capture_faces.py first to capture some faces.")
        return
    
    print(f"✅ Found {len(faces)} face images from {len(name_to_id)} persons")
    
    # Create the recognizer and train
    print("🔄 Training the model...")
    recognizer = cv2.face.LBPHFaceRecognizer_create()
    recognizer.train(faces, ids)
    
    # Save the model
    trainer_path = os.path.join(config.TRAINER_DIR, 'trainer.yml')
    recognizer.save(trainer_path)
    
    # Save name mapping for later use
    name_map_path = os.path.join(config.TRAINER_DIR, 'name_mapping.pkl')
    with open(name_map_path, 'wb') as f:
        pickle.dump({v: k for k, v in name_to_id.items()}, f)
    
    print(f"✅ Model trained and saved to: {trainer_path}")
    print("\n📊 Training Summary:")
    print(f"   - Total persons: {len(name_to_id)}")
    print(f"   - Total images: {len(faces)}")
    print(f"   - Images per person: {len(faces)//len(name_to_id)}")
    
    # Show the mapping
    print("\n📝 Person ID Mapping:")
    for name, id in name_to_id.items():
        print(f"   ID {id}: {name}")

if __name__ == "__main__":
    train_model()