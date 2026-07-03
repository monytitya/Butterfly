import time
import pyautogui 
import pyperclip

pyautogui.FAILSAFE = True
print("Clickk Telegram/Messenger chat input NOW...")
time.sleep(5)

message = "Pong tver ey!!!"
pyperclip.copy(message)

for i in range(10):
    pyautogui.hotkey("ctrl", "v")
    pyautogui.press("enter")
