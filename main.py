from client import generate_reply
import pyautogui
import pyperclip
import pygetwindow as gw
import time
import re


# Step 1: Find WhatsApp window
windows = gw.getWindowsWithTitle("WhatsApp")

if not windows:
    print("WhatsApp window not found!")
    exit()




def is_last_message_from_sender(chat_log, sender_name="Abhi Buddy"):
    # Find all message headers like: [5:41 pm, 2/12/2026] Abhi Buddy:
    senders = re.findall(r'\[\d{1,2}:\d{2}\s*[ap]m,\s*\d{1,2}/\d{1,2}/\d{4}\]\s*(.*?):', chat_log, re.IGNORECASE)
    
    if not senders:
        return False
        
    # Check if the very last sender matches sender_name
    return senders[-1].strip() == sender_name

# 

# Step 3: Click WhatsApp at updated coordinates
pyautogui.click(1141, 1057)
time.sleep(1)

while True:
    # Step 4: Select chat text
    pyautogui.moveTo(918, 233)
    pyautogui.dragTo(1418, 905, duration=2, button='left')

    time.sleep(1)

    # Step 5: Copy selected text
    pyautogui.hotkey('ctrl', 'c')
    time.sleep(2)

    # Step 6: Store clipboard content
    copied_text = pyperclip.paste()
    print(copied_text)

    pyautogui.click(1200, 950)
    if is_last_message_from_sender(copied_text):
            
        # pyautogui.click(1200, 950)

        # print("Copied WhatsApp Text:")
        # print(repr(copied_text))


        reply = generate_reply(copied_text)

        pyperclip.copy(reply)


        pyautogui.click(1074, 962)
        time.sleep(1)


        pyautogui.hotkey('ctrl', 'v')
        time.sleep(1)


        pyautogui.press('enter')