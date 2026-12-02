from client import generate_reply
import pyautogui
import pyperclip
import pygetwindow as gw
import win32gui
import win32con
import time


# Step 1: Find WhatsApp window
windows = gw.getWindowsWithTitle("WhatsApp")

if not windows:
    print("WhatsApp window not found!")
    exit()

whatsapp = windows[0]
hwnd = whatsapp._hWnd

# Step 2: Activate WhatsApp
win32gui.ShowWindow(hwnd, win32con.SW_RESTORE)
win32gui.SetForegroundWindow(hwnd)

time.sleep(2)

# Step 3: Click WhatsApp at updated coordinates
pyautogui.click(1141, 1057)
time.sleep(1)

# Step 4: Select chat text
pyautogui.moveTo(918, 233)
pyautogui.dragTo(1418, 905, duration=2, button='left')

time.sleep(1)

# Step 5: Copy selected text
pyautogui.hotkey('ctrl', 'c')
time.sleep(1)

# Step 6: Store clipboard content
copied_text = pyperclip.paste()

pyautogui.click(1200, 950)

# print("Copied WhatsApp Text:")
# print(repr(copied_text))


reply = generate_reply(copied_text)

pyperclip.copy(reply)


pyautogui.click(1074, 962)
time.sleep(1)


pyautogui.hotkey('ctrl', 'v')
time.sleep(1)


pyautogui.press('enter')