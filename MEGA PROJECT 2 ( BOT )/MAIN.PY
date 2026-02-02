import pyautogui
import pyperclip
import time

# Small delay so you can switch to the target window
time.sleep(2)

# 1️⃣ Click on the icon
pyautogui.click(1353, 1043)
time.sleep(1)

# 2️⃣ Drag to select text
pyautogui.moveTo(786, 166)
pyautogui.dragTo(1824, 872, duration=1, button='left')

time.sleep(0.5)

# 3️⃣ Copy selected text (Ctrl + C)
pyautogui.hotkey('ctrl', 'c')
time.sleep(0.5)

# 4️⃣ Get text from clipboard
copied_text = pyperclip.paste()

print("Copied text:")
print(copied_text)
# 5️⃣ Optional: Save to a file