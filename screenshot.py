import pyautogui
import tkinter as tk
from tkinter import messagebox
import time

def take_screenshot():
    messagebox.showwarning("Waiting...", "Screenshot will be taken in 10 seconds...")
    time.sleep(10)
    timestamp = time.strftime("%Y-%m-%d_%H-%M-%S")
    fileName = f"screenshot_{timestamp}.png"
    screenshot = pyautogui.screenshot()
    screenshot.save(fileName)
    messagebox.showinfo("Screenshot saved", "Screenshot saved successfuly!")

root = tk.Tk()
root.title = "Screenshot App"

btn_scr = tk.Button(root, text="Take a screenshot", command=take_screenshot)
btn_scr.grid(row=0, column=0, columnspan=2, pady=10)

root.mainloop()
