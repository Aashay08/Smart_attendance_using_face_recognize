"""
Script 3: Real-time attendance marking
"""

import cv2
import os
import pickle
import time
from utils.face_utils import FaceUtils
from utils.attendance_utils import AttendanceUtils
import config

class AttendanceSystem:
    def __init__(self):
        self.face_utils = FaceUtils()
        self.attendance_utils = AttendanceUtils()
        self.marked_today = set()  # Track who's been marked in this session
        self.name_map = {}
        
        # Load the trained model
        if not self.face_utils.load_recognizer():
            print("❌ No trained model found!")
            print("Please run train_model.py first.")
            exit()
        
        # Load name mapping
        name_map_path = os.path.join(config.TRAINER_DIR, 'name_mapping.pkl')
        if os.path.exists(name_map_path):
            with open(name_map_path, 'rb') as f:
                self.name_map = pickle.load(f)
        else:
            print("⚠️ Name mapping not found. Using ID numbers only.")
    
    def get_name_from_id(self, id):
        """Convert ID to name"""
        return self.name_map.get(id, f"Person_{id}")
    
    def run(self):
        """Main attendance marking loop"""
        
        print("\n🚀 Starting Attendance System...")
        print("Press 'q' to quit")
        print("Press 'r' to reset today's marked list")
        print("-" * 50)
        print("⚠️  Make sure the camera window is ACTIVE when pressing keys")
        print("   Press 'q' or ESC to quit, 'r' to reset marked list\n")
        
        # Initialize camera
        cam = cv2.VideoCapture(config.CAMERA_ID)
        cam.set(cv2.CAP_PROP_FRAME_WIDTH, config.CAMERA_WIDTH)
        cam.set(cv2.CAP_PROP_FRAME_HEIGHT, config.CAMERA_HEIGHT)
        
        # Check if camera opened successfully
        if not cam.isOpened():
            print("❌ Error: Could not open camera.")
            print("   Check if camera is connected and not being used by another app.")
            return
        
        # For FPS calculation
        prev_time = time.time()
        fps = 0
        
        while True:
            ret, img = cam.read()
            if not ret:
                print("Failed to grab frame")
                break
            
            # Calculate FPS
            current_time = time.time()
            fps = 1 / (current_time - prev_time)
            prev_time = current_time
            
            # Detect faces
            faces, gray = self.face_utils.detect_faces(img)
            
            # Process each detected face
            for (x, y, w, h) in faces:
                # Draw rectangle around face
                cv2.rectangle(img, (x, y), (x + w, y + h), (255, 0, 0), 2)
                
                # Predict the face
                id, confidence = self.face_utils.recognizer.predict(gray[y:y+h, x:x+w])
                
                # Get name and determine color based on confidence
                if confidence < config.CONFIDENCE_THRESHOLD:
                    name = self.get_name_from_id(id)
                    status = "RECOGNIZED"
                    color = (0, 255, 0)  # Green
                    
                    # Mark attendance if not already marked
                    if name not in self.marked_today:
                        time_marked = self.attendance_utils.mark_attendance(name)
                        self.marked_today.add(name)
                        print(f"✅ {name} marked present at {time_marked}")
                else:
                    name = "Unknown"
                    status = "UNKNOWN"
                    color = (0, 0, 255)  # Red
                
                # Display name and confidence
                label = f"{name} ({status})"
                conf_text = f"Conf: {100 - confidence:.1f}%" if confidence < 100 else "Conf: Low"
                
                cv2.putText(img, label, (x, y - 10), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)
                cv2.putText(img, conf_text, (x, y + h + 20), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 1)
            
            # Display info
            cv2.putText(img, f"Marked: {len(self.marked_today)}", (10, 30),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)
            cv2.putText(img, f"FPS: {fps:.1f}", (10, 60),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
            
            # Show the frame
            cv2.imshow('Smart Attendance System', img)
            
            # Handle key presses - IMPROVED VERSION
            key = cv2.waitKey(1) & 0xFF
            
            # Multiple ways to quit
            if key == ord('q') or key == ord('Q') or key == 27:  # 27 is ESC key
                print("\n👋 Shutting down...")
                break
            elif key == ord('r') or key == ord('R'):
                self.marked_today.clear()
                print("🔄 Reset today's marked list")
            
            # Also check if window was closed manually
            try:
                if cv2.getWindowProperty('Smart Attendance System', cv2.WND_PROP_VISIBLE) < 1:
                    print("\n👋 Window closed, shutting down...")
                    break
            except:
                pass
        
        # Cleanup
        cam.release()
        cv2.destroyAllWindows()
        
        # Show summary
        print("\n📊 Session Summary:")
        print(f"   Total marked today: {len(self.marked_today)}")
        for name in sorted(self.marked_today):
            print(f"   - {name}")

if __name__ == "__main__":
    try:
        system = AttendanceSystem()
        system.run()
    except KeyboardInterrupt:
        print("\n\n👋 Program interrupted by user. Shutting down...")
    except Exception as e:
        print(f"\n❌ An error occurred: {e}")