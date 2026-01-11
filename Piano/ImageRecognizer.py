#This script locates the image stickman.png in the region we give it and tell you if it can see it
from pyautogui import *
import time  
import keyboard
import random
import win32api, win32con, pyautogui


#from helpers.win32_helpers import Win32Helpers
#--------------------------------------------------------------------
time.sleep(2)

def click(x,y):
    win32api.SetCursorPos((x,y))
    win32api.mouse_event(win32con.MOUSEEVENTF_LEFTDOWN,0,0)
    win32api.mouse_event(win32con.MOUSEEVENTF_LEFTUP,0,0)
    
#--------------------------------------------------------------------

# Color:   (r,g,b)

while 1:
    if pyautogui.locateOnScreen('TryAgainIcon.png', region=(1011,733,405,107), grayscale=True, confidence=0.8) != None:
        #print("I can see it")
        click(1212, 767)
        time.sleep(0.5)
        if pyautogui.locateOnScreen('BattleIcon.png', region=(1011,733,405,107), grayscale=True, confidence=0.8) != None:
            click(1212, 767)
            time.sleep(0.5)
    else:
        print("I am unable to see it")
        time.sleep(0.5)
