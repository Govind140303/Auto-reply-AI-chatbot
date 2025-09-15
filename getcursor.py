# Cursor helper
# Prints your mouse coordinates every 2 seconds. Press Ctrl+C to stop.
import time
import pyautogui

print("Move your mouse to the desired location. Coords will print every 2s. Ctrl+C to stop.\n")
try:
    while True:
        x, y = pyautogui.position()
        print(f"Current mouse position: ({x}, {y})")
        time.sleep(2)
except KeyboardInterrupt:
    print("\nStopped.")
