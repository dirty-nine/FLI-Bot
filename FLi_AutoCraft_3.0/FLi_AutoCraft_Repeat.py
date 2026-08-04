

#python "C:\Users\Nathaniel Wan\Desktop\VS Code Files\FLi_AutoCraft_3.0\FLi_AutoCraft_Repeat.py"
# '''
# How to run:
# - open cmd in administrator
# - type: python "C:\Users\Nathaniel Wan\Desktop\VS Code Files\FLi_AutoCraft_3.0\FLi_AutoCraft_Repeat.py"
#    in cmd and press enter
# - once the completion bar is on screen, press shift
# - when want to force terminate process, hold esc
# '''

print("\nInitializing...")

import pyautogui
import time
import keyboard
import random
import win32api, win32con, win32gui

'''main method'''
def main():
    print(">> MAIN STARTING...\n")
    randX, randY = getRandomCoordNearCenter()
    win32api.SetCursorPos((int(randX), int(randY)))
    playerPosition = 2
    step = 0
    
    while True:
        print(f'.step_{step}')
        time.sleep(0.03)

        # completion check
        if (getPixelColor(520, 930) == (70,42,15) or getPixelColor(329, 966) == (77,30,12) or getPixelColor(1324, 137) == (226,96,19) or 
            (92 < getPixelColor(363,955)[0] < 97 and 37 < getPixelColor(363,955)[1] < 44 and 16 < getPixelColor(363,955)[2] < 22)):
            print('\n>> Completion Reached...')
            break
        
        #set actionPosition
        actionPosition = getActionPosition()


        '''
        #use ult when ready
        if (getPixelColor(273, 59) == (255, 255, 255)):
            keyPress('q')
        '''
        
        
        #do action when already on it
        if actionPosition == -1:
            doAction()
        else:
            playerPosition = movePlayer(actionPosition, playerPosition)
            print(f"AP: {actionPosition} | PP: {playerPosition}\n")
            doAction()
        
        if keyboard.is_pressed('esc'):
            print('\n>> Force Termination...')
            break
        
        step += 1
    
    print('>> MAIN END <<')
        
        
        
'''interface with windows methods'''
def movePlayer(actionPosition, playerPosition):
    while playerPosition != actionPosition:
        if actionPosition < playerPosition:
            keyPress('a')
            playerPosition -= 1
        else:
            keyPress('d')
            playerPosition += 1
        time.sleep(0.0005)
    print(f"\n>new pos: {playerPosition}")
    return playerPosition


def doAction():
    action = None
    while getPixelColor(566, 208) == (150, 244, 133) or getPixelColor(966, 208) == (150, 244, 133) or getPixelColor(1366, 208) == (150, 244, 133):
        #hold
        action = "Hold"
        win32api.mouse_event(win32con.MOUSEEVENTF_LEFTDOWN,0,0)
        time.sleep(0.01)
    if action == "Hold":
        time.sleep(0.01)##shortDelay()
        win32api.mouse_event(win32con.MOUSEEVENTF_LEFTUP,0,0)
        print(f'act> {action} sucessful')
    
    while getPixelColor(550, 220) == (255, 177, 144) or getPixelColor(950, 220) == (255, 177, 144) or getPixelColor(1350, 220) == (255, 177, 144):
        #tap
        action = "Tap"
        click(*getRandomCoordNearCenter())
        print(f'act> {action} sucessful')
        time.sleep(0.1)##shortDelay()
    
    while getPixelColor(510, 340) == (255, 248, 228) or getPixelColor(910, 340) == (255, 248, 228) or getPixelColor(1310, 340) == (255, 248, 228):
        #click
        action = "Click"
        click(*getRandomCoordNearCenter())
        print(f'act> {action} sucessful')
        time.sleep(0.01)##shortDelay()
    if action != None:
        time.sleep(0.01)
    
        
def click(x,y):
    win32api.SetCursorPos((int(x), int(y)))
    win32api.mouse_event(win32con.MOUSEEVENTF_LEFTDOWN,0,0)
    time.sleep(0.01)##shortDelay()
    win32api.mouse_event(win32con.MOUSEEVENTF_LEFTUP,0,0)
   
def keyPress(key):
    pyautogui.keyDown(key)
    time.sleep(0.005)
    pyautogui.keyUp(key)

def getPixelColor(x, y):
    r, g, b = pyautogui.pixel(int(x), int(y))
    return (r, g, b)
    
    
    
'''helper methods'''
def getActionPosition():
    if getPixelColor(530, 540) == (25, 14, 3):
        return 1
    elif getPixelColor(930, 540) == (25, 14, 3):
        return 2
    elif getPixelColor(1330, 540) == (25, 14, 3):
        return 3
    return -1

def getRandomCoordNearCenter():
    return (random.random()*6+957, random.random()*6+837)

def shortDelay(): 
    time.sleep(random.random()*0.01+0.06)
    
##########################################################################
#############################      MAIN      #############################
##########################################################################
if __name__ == '__main__':
    hwnd = win32gui.GetForegroundWindow()
    win32gui.SetWindowPos(hwnd, win32con.HWND_TOPMOST, 0, 0, 0, 0,
                        win32con.SWP_NOMOVE | win32con.SWP_NOSIZE)

    #get repeat mode
    isRepeatText = input("Repeat Mode? (y/n)\n")
    isRepeat = False
    if (isRepeatText == "y" or isRepeatText == "Y" or isRepeatText == "1"):
        isRepeat = True
        
    #detect when to start
    print("Awaiting Shift...\n")
    keyboard.wait("shift")

    main()

    #if repeat mode, execute below
    while isRepeat: 
        print("\n")
        print("Reinitialization  1 / 3\n")
        while True:
            
            if keyboard.is_pressed('esc'):
                break
            if getPixelColor(1329, 139) == (226, 96, 19): #banner
                time.sleep(1.4)
                keyPress('space')
                print("Reinitialization  2 / 3\n")
                while True:
                    if keyboard.is_pressed('esc'):
                        break
                    if getPixelColor(1310, 480) == (112, 65, 16): #craft again word
                        time.sleep(0.7)
                        keyPress('s')
                        time.sleep(0.02)
                        keyPress('space')
                        print("Reinitialization  3 / 3\n")
                        while True:
                            if keyboard.is_pressed('esc'):
                                break
                            if getPixelColor(380, 949) == (90, 73, 57):
                                main()
                                break
                            time.sleep(0.05)
                        break
                    time.sleep(0.05)
                # break
            time.sleep(0.05)
        time.sleep(2)
        if keyboard.is_pressed('esc'):
            print('\n>> Force Termination Final...')
            break
        else:
            isRepeatText = input("Again? (y/n)")
            if isRepeatText == "y" or isRepeatText == "Y" or isRepeatText == "1":
                main()
            else:
                print('\n>> Force Termination Final...')
                break
        
        
    print('\n>> Program Complete <<')

