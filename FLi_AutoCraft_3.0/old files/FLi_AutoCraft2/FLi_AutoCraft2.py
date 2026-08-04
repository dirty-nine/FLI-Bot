import pyautogui
import time
import keyboard
import numpy as np
import random
import win32api, win32con

time.sleep(3)
print("go!")
start_time = time.perf_counter()

def click(x,y):
    win32api.SetCursorPos((x,y))
    win32api.mouse_event(win32con.MOUSEEVENTF_LEFTDOWN,0,0)
    #time.sleep((random.random()*0.48)+0.98)
    win32api.mouse_event(win32con.MOUSEEVENTF_LEFTUP,0,0)
  
while ((keyboard.is_pressed('esc') == False)):
    
    playerPosition = 2
    mouseSpriteX = pyautogui.locateOnScreen('CompleteSprite.PNG', grayscale=True, confidence=0.8)
    
    #get spot to go in 1-3 format
    desiredPosition = 1
    

end_time = time.perf_counter()
elapsed_time = end_time - start_time
print(f"\nProgram executed in {elapsed_time:.4f} seconds.")