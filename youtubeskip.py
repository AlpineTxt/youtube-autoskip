import cv2
import pyautogui
import numpy as np
import keyboard
import time

# Load the template once
template = cv2.imread("skip.png", cv2.IMREAD_GRAYSCALE)
w, h = template.shape[::-1]

running = False  # state toggle

def find_and_click():
    screenshot = pyautogui.screenshot()
    screenshot = cv2.cvtColor(np.array(screenshot), cv2.COLOR_RGB2GRAY)

    res = cv2.matchTemplate(screenshot, template, cv2.TM_CCOEFF_NORMED)
    threshold = 0.8
    loc = np.where(res >= threshold)

    for pt in zip(*loc[::-1]):
        x, y = pt[0] + w // 2, pt[1] + h // 2
        print(f"[+] Found skip button at {x},{y} — clicking")
        pyautogui.click(x, y)
        return True
    return False

print("Press F8 to toggle bot ON/OFF. Press ESC to quit.")

while True:
    if keyboard.is_pressed("esc"):
        print("Exiting bot...")
        break

    if keyboard.is_pressed("f8"):
        running = not running
        print("Bot running:", running)
        time.sleep(0.5)  # debounce

    if running:
        clicked = find_and_click()
        if not clicked:
            print("[-] Skip button not found this cycle")
        time.sleep(1)  # scan interval