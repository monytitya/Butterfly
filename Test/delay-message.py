import time
import pyautogui
import pyperclip

pyautogui.FAILSAFE = True

print("Click Telegram/Messenger chat input NOW...")
time.sleep(5)   # អោយពេលអ្នក click chat box

message = "មករៀន​អត់"
pyperclip.copy(message)
message = "ឃើញហើយReply ផង"
pyperclip.copy(message)

for i in range(10):
    pyautogui.hotkey("ctrl", "v")
    pyautogui.press("enter")
    time.sleep(2)    # ⬅ delay 2 វិនាទី មុនផ្ញើបន្ទាប់