#python "C:\Users\Nathaniel Wan\Desktop\VS Code Files\FLi_AutoCraft_3.0\FLi_AutoCraft_3.0.py"
print("\nInitializing...")

import pyautogui
import time
import keyboard
import random
import win32api, win32con, win32gui
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

######################################################################
def keyPress(key):
    pyautogui.keyDown(key)
    time.sleep(0.01)
    pyautogui.keyUp(key)   
    
######################################################################


keyboard.wait(',')
while True:
    keyPress('d')
    time.sleep(0.01)
    keyPress('d')
    time.sleep(0.01)
    keyPress('a')
    time.sleep(0.01)
    keyPress('a')
    time.sleep(0.01)
    if keyboard.is_pressed('esc'):
        break
    