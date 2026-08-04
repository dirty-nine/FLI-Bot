import time
import win32con, win32gui
from . import imageDetect as imd
from . import ActionHelpers as ah
import os


'''
How to run code the script:
- run as administrator
- just go to a deposit, left click/ x button
- itll do the rest
- to end the program, just close the terminal
'''



# =================== MAIN ===================
def main():
    print(f'> autoMine start')
    clear()
    hwnd = win32gui.GetForegroundWindow()
    forceTopTerminal(hwnd)
    
    go = True
    while go:
        while isMining():
            miningSeq()
        go = not checkAbort()
        time.sleep(0.1)
    
    end(hwnd)
    
    
    
# =================== MINING SEQ ===================

# the main mining squence involving inspecting, moving, and hitting
def miningSeq():
    print('> miningSeq start')
    getInPosition()
    onSweet = True
    while onSweet and isMining():
        hit()
        if isMining():
            onSweet = checkSweet()
        time.sleep(0.3)
    
       
def getInPosition():
    print('> getInPosition start')
    deposit = getDeposit()
    print(f'[Deposit]: {deposit}')
    
    time.sleep(0.05)
    
    position = inspect() #if position <= 1
    print(f'[Position]: {position}')
    time.sleep(0.1) #[BUG] need a sleep to account for inspect animation before start moving
        
    if position == 0: moveRotation(180, deposit)
    elif position == 2: moveRotation(90, deposit)
    
    if position == 2: 
        position = inspect()
        time.sleep(1) #[BUG] need a sleep to account for inspect animation before start moving
        if position == 0: moveRotation(180, deposit)
  
     
def inspect():
    print('> inspect start')
    time.sleep(0.05)
    ah.keyPress('r') 
    time.sleep(1.1) #[BUG] READJUST FOR PROPER DELAY
    position = -1
    count = 0
    while position == -1:
        position = getPosition()
        print(f'> [position]: {position}')
        time.sleep(0.2)
        count += 1
        if count > 20:
            print('>>> [ERROR] POSITION COULDNT BE FOUND')
            quit()
    print('> inspect end')
    return position
    

def hit(): # [BUG] NEEDS IMPLEMENTATION OF FINAL HIT LOGIC
    print('> hit start')
    ah.mouseHold('left', 0.81) #[BUG] ADJUST TO PROPER HOLDING TIME





# =================== MOVEMENT ===================

def moveRotation(degrees, type = 0):
    print(f'> moveRotation start | {degrees}, {type}')
    # |KEY| type num : deposit
    #       0 : small deposit
    #       1 : superior deposit
    #       2 : great deposit
    #       3 : boss deposit
    
    delay = None
    if type == 0 or type == 1: #small & superior deposit
        delay = 3.877 / 360 * degrees #3.877-3.888
        
    elif type == 2: #great deposits
        delay = 5.135 / 360 * degrees #5.13-5.15
        
    elif type == 3: #boss deposits [BUG] DIFFERENT BOSSES HAVE DIFFERENT CIRCUMFRENCES
        delay = 6.180 / 360 * degrees #6.17-6.2
        
    ah.hold('d', delay)   
    


# =================== POSITION DETECTION ===================

# detecting position icon functions 
def getPosition():
    print(f'> getPosition start')
    if isClose(): return 2
    elif isFar(): return 0
    elif isFound(): return 1
    else: return -1
      
       
def isFound():
    confidence = imd.findIconConfidence(
        r'C:\Users\Nathaniel Wan\Desktop\VS Code Files\FLi_AutoMine\foundIcon.png', 
        250, 900, 100, 300)
    if (confidence > 0.72):
        return True
    
    
def isClose():
    confidence = imd.findIconConfidence(
        r'C:\Users\Nathaniel Wan\Desktop\VS Code Files\FLi_AutoMine\closeIcon.png', 
        290, 930, 45, 205)
    if (confidence > 0.9):
        return True
    
    
def isFar():
    confidence = imd.findIconConfidence(
        r'C:\Users\Nathaniel Wan\Desktop\VS Code Files\FLi_AutoMine\farIcon.png', 
        300, 925, 65, 180)
    if (confidence > 0.9):
        return True    
   
   
   
# =================== DEPOSIT DETECTION ===================

def getDeposit():
    print(f'> getDeposit start')
    if isGreat(): return 2
    elif isSuperior(): return 1
    elif isDeposit(): return 0
    return 3
    
    
def isDeposit():
    confidence = imd.findIconConfidence(
        r'C:\Users\Nathaniel Wan\Desktop\VS Code Files\FLi_AutoMine\depositIcon.png', 
        185, 730, 630, 440)
    if (confidence > 0.87):
        return True


def isSuperior():
    confidence = imd.findIconConfidence(
        r'C:\Users\Nathaniel Wan\Desktop\VS Code Files\FLi_AutoMine\superiorIcon.png', 
        185, 550, 630, 465)
    if (confidence > 0.87):
        return True
    
    
def isGreat():
    confidence = imd.findIconConfidence(
        r'C:\Users\Nathaniel Wan\Desktop\VS Code Files\FLi_AutoMine\greatIcon.png', 
        185, 550, 630, 465)
    if (confidence > 0.87):
        return True



# =================== MISC CHECKS ===================

# determine if player is mining correctly
def isMining():
    return (ah.getPixelColor(1840, 628) == (229, 254, 233) 
            and ah.getPixelColor(1853, 564) == (20, 173, 237))


def isSweet(): 
    print(f'> isSweet start')
    confidence = imd.findIconConfidence(
        r'C:\Users\Nathaniel Wan\Desktop\VS Code Files\FLi_AutoMine\sweetIcon.png', 
        5, 475, 800, 642) 
    lucky_confidence = 0
    if confidence <= 0.7:
        lucky_confidence = imd.findIconConfidence(
            r'C:\Users\Nathaniel Wan\Desktop\VS Code Files\FLi_AutoMine\luckySweetIcon.png', 
            5, 475, 800, 642) 
    
    if (confidence > 0.7 or lucky_confidence > 0.75):
        return True
    
    
'''        
# checks for sweet or lucky sweet icons for 2 seconds. if sees 
# sweet within the two seconds, returns True. else returns False
'''
def checkSweet():
    print('> checkSweet start')
    for i in range(10): #[BUG] ADJUST TO ACTUAL TIME 'SWEET' IS ON SCREEN (num in range = amt seconds * 10)
        if isSweet():
            print('> SWEET!')
            return True
        time.sleep(0.1)
    return False
    
    
# =================== TERMINAL HELPERS ===================

def checkAbort():
    time.sleep(1)
    abort = imd.findIconConfidence(
        r'C:\Users\Nathaniel Wan\Desktop\VS Code Files\FLi_AutoMine\abortIcon.png'
        )
    if abort > 0.98:
        return True
    return False


def forceTopTerminal(hwnd):
    win32gui.SetWindowPos(hwnd, win32con.HWND_TOPMOST, 0,0,0,0,
        win32con.SWP_NOMOVE | win32con.SWP_NOSIZE)
    
    
def undoForceTopTerminal(hwnd):
    win32gui.SetWindowPos(hwnd, win32con.HWND_NOTOPMOST, 0,0,0,0,
        win32con.SWP_NOMOVE | win32con.SWP_NOSIZE)


def end(hwnd):
    print('=> ABORTED')
    undoForceTopTerminal(hwnd)
    quit()
    

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

  
    
# =================== MAIN ===================
# main execute
if __name__ == '__main__':
    main()