import cv2
import mss 
import numpy as np
import logging

def findIconConfidence(templatePath, top = 0, left = 0, width = 0, height = 0):
    # get screen width and height
    if (width == 0 or height == 0):
        with mss.mss() as sct:
            monitor = sct.monitors[1]  # primary monitor
            width = monitor["width"]
            height = monitor["height"]
            
    template = cv2.imread(rf"{templatePath}")

    #get screenshot of screen
    region = {'top': top, 'left': left, 'width': width, 'height': height} #top is top left corner's y, left is its x
    with mss.mss() as sct:
        screenshot = sct.grab(region) 
        
    # reformat screenshot for in usable cv2 format
    img = np.array(screenshot)
    img = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)

    #get confidence
    result = cv2.matchTemplate(img, template, cv2.TM_CCOEFF_NORMED)
    confidence = result.max()
    return(confidence)

