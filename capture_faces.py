"""
Script 1: Capture face images for training
"""

import cv2
import os
import sys
import config
from utils.face_utils import FaceUtils

def capture_faces():
    """Capture face images for a new person"""
    
    # Get person's name
    person_name = input("Enter person's full name (e.g., john_doe): ").strip()
    if not person_name:
        print("Name cannot be empty!")
        return
    
    # Create directory for this person
    person_dir = os.path.join(config.DATA_DIR, person_name)
    os.makedirs(person_dir, exist_ok=True)
    
    # Initialize camera
    cam = cv2.VideoCapture(config.CAMERA_ID)
    cam.set(cv2.CAP_PROP_FRAME_WIDTH, config.CAMERA_WIDTH)
    cam.set(cv2.CAP_PROP_FRAME_HEIGHT, config.CAMERA_HEIGHT)
    
    # Initialize face detector
    face_utils = FaceUtils()
    count = 0
    
    print(f"\n📸 Capturing faces for: {person_name}")
    print("Press SPACE to capture, ESC to exit")
    print(f"Target: {config.TRAINING_IMAGES_PER_PERSON} images\n")
    
    while True:
        ret, img = cam.read()
        if not ret:
            print("Failed to grab frame")
            break
        
        # Detect faces
        faces, gray = face_utils.detect_faces(img)
        
        # Draw rectangles around detected faces
        for (x, y, w, h) in faces:
            cv2.rectangle(img, (x, y), (x + w, y + h), (255, 0, 0), 2)
            
            # Display count
            cv2.putText(img, f"Captured: {count}/{config.TRAINING_IMAGES_PER_PERSON}", 
                       (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        
        # Show the frame
        cv2.imshow('Capture Faces - Press SPACE to capture, ESC to exit', img)
        
        # Handle key presses
        key = cv2.waitKey(1) & 0xFF
        
        if key == 27:  # ESC key
            print("\n❌ Capture cancelled by user")
            break
        elif key == 32:  # SPACE key
            if len(faces) > 0:
                # Save the first detected face
                (x, y, w, h) = faces[0]
                face_roi = gray[y:y+h, x:x+w]
                
                # Save the face image
                count += 1
                filename = os.path.join(person_dir, f'face_{count}.jpg')
                cv2.imwrite(filename, face_roi)
                print(f"✅ Captured image {count}/{config.TRAINING_IMAGES_PER_PERSON}")
                
                if count >= config.TRAINING_IMAGES_PER_PERSON:
                    print(f"\n🎉 Successfully captured {count} images for {person_name}")
                    break
            else:
                print("⚠️ No face detected! Please position your face in the frame.")
    
    # Cleanup
    cam.release()
    cv2.destroyAllWindows()
    
    if count > 0:
        print(f"\n✅ Images saved in: {person_dir}")
        print(f"📊 Total images captured: {count}")
    else:
        print("\n❌ No images were captured")

if __name__ == "__main__":
    capture_faces()