from FLi_AutoCraft import FLi_AutoCraft as autoCraft
from FLi_AutoMine import FLi_AutoMine as autoMine

import time
import keyboard

    
def main():
    if autoCraft.isCrafting():
        print('CRAFTING!')
        timer = 0
        while timer <= 15: #[BUG] match timer number to max delay from 'CRAFTING START!' to when can actully move
            if autoCraft.getActionPosition() != -1 or autoCraft.isClick() or autoCraft.isTap() or autoCraft.isHold():
                timer = 16
                print('TIMER SKIPPED')
            else: time.sleep(0.1)
            timer += 1
        autoCraft.main()
    while autoMine.isMining():
        autoMine.miningSeq()
        checkForceTerminate()
    
def checkForceTerminate():
    if keyboard.is_pressed('esc'):
        print('\n>> Force Termination...')
        return True
    return False

def waitForShit(x = True):
    if x:
        print("\nAwaiting shift...\n")
        keyboard.wait('shift')

if __name__ == '__main__':
    
    waitForShit(False)
    go = True
    while True:
        main()
        go = not checkForceTerminate()
        time.sleep(0.13)
        
