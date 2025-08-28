import pyautogui
import keyboard
import time

print("Press ctl + alt + k to take screenshot or esc to exit.")

while(True):
    if keyboard.is_pressed("ctrl+alt+k"):
        timestamp = time.strftime("%Y-%m-%d_%H-%M-%S")
        fileName = f"screenshot_{timestamp}.png"
        screenshot = pyautogui.screenshot()
        screenshot.save(fileName)
        time.sleep(0.5)
    elif keyboard.is_pressed("esc"):
        print("Exiting...")
        break
