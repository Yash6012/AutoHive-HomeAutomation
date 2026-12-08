import cv2
import os
from datetime import datetime
from picamera2 import Picamera2
import time
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

def create_folder(name):
    dataset_folder = BASE_DIR / "dataset"
    person_folder = dataset_folder / name
    person_folder.mkdir(parents=True, exist_ok=True)
    return person_folder

def capture_photos(name):
    folder = create_folder(name)
    
    # Initialize the camera
    picam2 = Picamera2()
    picam2.configure(picam2.create_preview_configuration(main={"format": 'XRGB8888', "size": (640, 480)}))
    picam2.start()

    # Allow camera to warm up
    time.sleep(2)

    photo_count = 0
    
    print(f"Taking photos for {name}. Press SPACE to capture, 'q' to quit.")
    
    while True:
        # Capture frame from Pi Camera
        frame = picam2.capture_array()
        
        # Display the frame
        cv2.imshow('Capture', frame)
        
        key = cv2.waitKey(1) & 0xFF
        
        if key == ord(' '):  # Space key
            photo_count += 1
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"{name}_{timestamp}.jpg"
            filepath = folder / filename
            cv2.imwrite(str(filepath), frame)
            print(f"Photo {photo_count} saved: {filepath}")
        
        elif key == ord('q'):  # Q key
            break
    
    # Clean up
    cv2.destroyAllWindows()
    picam2.stop()
    print(f"Photo capture completed. {photo_count} photos saved for {name}.")

if __name__ == "__main__":
    person_name = input("Enter the person's name for this dataset: ").strip()
    if not person_name:
        raise SystemExit("A non-empty person name is required.")
    if Path(person_name).name != person_name:
        raise SystemExit("The person name must not contain a path.")
    capture_photos(person_name)
