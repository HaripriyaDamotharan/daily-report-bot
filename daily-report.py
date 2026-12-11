import pyautogui
import time
from datetime import datetime

pyautogui.FAILSAFE = True
#pyautogui.PAUSE = 1.0

pyautogui.hotkey('command', 'space', interval=0.5)
time.sleep(1)
pyautogui.typewrite('Chrome', interval=0.5)
time.sleep(1)
pyautogui.press('enter')
time.sleep(1)
pyautogui.hotkey('command', 't')
time.sleep(1)
print("Step 1 :Chrome opened successfully.")

#90 529 848 575

pyautogui.typewrite('https://www.moneycontrol.com/news/business/economy/pm-modi-s-west-diplomacy-push-what-it-means-for-india-s-trade-deals-with-canada-eu-and-us-14099857.html')
time.sleep(1)
pyautogui.press('enter')
time.sleep(5)
pyautogui.moveTo(90, 529)
time.sleep(1)
pyautogui.mouseDown()
pyautogui.moveTo(848, 575, duration=2)
pyautogui.mouseUp()
time.sleep(1)
pyautogui.hotkey('command', 'c')
time.sleep(1)

print("Step 2 :Title copied successfully.")

pyautogui.hotkey('command', 'space', interval=0.5)
time.sleep(1)
pyautogui.typewrite('Excel', interval=0.5)
time.sleep(1)
pyautogui.press('enter')
time.sleep(10)
pyautogui.click(1377, 778)

print("Step 3 :Excel opened successfully.")

pyautogui.write(datetime.now().strftime("%Y-%m-%d"), interval=0.5)
pyautogui.press('enter')
time.sleep(1)
#pyautogui.press('left')
pyautogui.hotkey('command', 'v', interval=0.5)
pyautogui.press('down')
pyautogui.press('down')
pyautogui.press('down')
pyautogui.press('down')
pyautogui.press('down')
time.sleep(1)
pyautogui.write("Good for outdoor activities")
#time.sleep(1)
pyautogui.press('enter')

print("Step 4 :Data entered successfully.")

pyautogui.hotkey('command', 's')
time.sleep(1)
pyautogui.write('daily_report_2026-12-09')
time.sleep(1)
pyautogui.press('enter')

print("Step 5 :File saved successfully.")
