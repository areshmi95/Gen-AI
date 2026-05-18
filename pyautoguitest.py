import pyautogui
import time

# Wait 5 seconds before starting
print("Starting in 5 seconds...")
time.sleep(5)

# Move mouse to x=500, y=300
pyautogui.moveTo(500, 300, duration=1)

print("Switch to your target window...")
time.sleep(5)

# Click first to focus the window
pyautogui.click(500, 300)

time.sleep(1)

# Type text slowly
pyautogui.write("Hello World", interval=0.2)