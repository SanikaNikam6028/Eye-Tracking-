import time
import cv2
from modules.eye_tracker import EyeTracker
from modules.cursor_control import CursorControl
from modules.blink_detection import CursorAutoClick

def training_mode():
    print("\nWelcome to the Eye-Tracking Training Mode!")
    print("In this mode, you'll get a feel for how the system works.")

    # Step 1: Camera Setup Guide
    print("\nStep 1: Adjust your camera to ensure your face is clearly visible.")
    print("Make sure your eyes are fully visible and the camera is focused on your face.")
    input("Press Enter to continue once you're ready...")

    # Step 2: Eye Movement Training
    print("\nStep 2: Eye Movement Training")
    print("Move your eyes around, and the system should follow your eye movement.")
    print("Look left, right, up, and down.")
    input("Press Enter to continue once you're ready...")

    # Step 3: Cursor Hold Training (3 sec click)
    print("\nStep 3: Cursor Hold Training")
    print("Hold the cursor in one place for 3 seconds to simulate a click.")
    input("Press Enter to continue once you're ready...")

    print("\nTraining Mode Complete! The system will now start tracking your eyes.")

def main():
    # Training phase
    training_mode()

    # Initialize the modules after training
    print("\nInitializing modules...")
    eye_tracker = EyeTracker()
    cursor_control = CursorControl()
    hold_click_detector = CursorAutoClick()
    print("Modules initialized successfully.")

    # Start capturing frames and tracking eyes
    while True:
        frame, eye_positions = eye_tracker.get_eye_positions()

        if frame is None:
            print("Failed to capture frame!")
            break

        # Move cursor based on eye position
        if eye_positions:
            cursor_control.move_cursor(eye_positions)

        # Check if the cursor is held in place for 3 sec
        hold_click_detector.check_hold_click()

        # Display the video feed
        cv2.imshow("Camera Feed", frame)

        # Exit condition: Press 'q' to quit
        if cv2.waitKey(1) & 0xFF == ord('q'):
            print("Exiting...")
            break

    # Release the webcam and close OpenCV window
    cv2.destroyAllWindows()

if __name__ == "__main__":
    print("Starting the application...")
    main()
