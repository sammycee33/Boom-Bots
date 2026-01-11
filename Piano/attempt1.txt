from pyautogui import *
import pyautogui
import time, keyboard, math
import random, win32api, win32con
from operator import add, sub


# Region: (Left, Top, Width, Height) = (300, 170, 1000, 60)
#    (  Left-Right  ) --> [ x = 300-1300 ]  [ y=170-230 ]
# RGB Color: (214, 185, 150 or 153)
# HEX Code: D6B996
# Song bpm = 200
# Song time sig = 9/8

# Video: https://www.youtube.com/watch?v=b3E6E6hYSSI


time.sleep(1.1)

notes1 = [555,579,742,844,881,893,925,962,990,1004,1033,1072,1085,1116,1154,1181,1196]  # X-Coords of note drops (middle pixel)
notes = [452, 511, 528, 542, 558, 579, 587, 592, 601, 616, 632, 663, 694, 710, 727, 742, 760, # X-Coords of all note drops (middle pixel)
         777, 807, 818, 844, 848, 862, 881, 893, 925, 962, 990, 1004, 1032, 1033, 1072, 1085, 
         1116, 1154, 1181, 1196]
bpm = []  # Track iteration
width, height = 1000, 60


def locateNotes(xSamplingPoints = 17, ySamplingPoints = 1) -> list | list:
    global screenshot, screenshotData, screenshotSize

    # Initialize sampling constants
    noteColors = ( 
        # Yellow Note 1      Yellow Note 2     Yellow Note 3    Yellow Note 4    
        ( 214, 185, 150 ), ( 214, 185, 153 ), ( 214, 185, 153), ( 130, 100, 15 )
    )
    objectColorDeltaShifts = ( -3, -3, 0, 3, 2, 2, 0, 0, 0, -5 ) # Adjusts detection tolerances
    maxObjectColorDelta = 20 # The default max difference for color sample to be considered a fruit

    # Initialize point distribution variables
    xConstrain = lambda x: min(max(x, 0), width)
    yConstrain = lambda y: min(max(y, 0), height)
    left, upper, right, lower = 0, 0, 1000, 60
    yDelta, xDelta = lower - upper, right - left
    yStep, xStep = math.ceil(yDelta / ySamplingPoints), math.ceil(xDelta / xSamplingPoints)

    noteCollection = []
    rgb = []

    # Iterate through each sampling point position
    for x in notes:
    #print(x)
        r, g, b = pic.getpixel((x - 300, 25))
        rgb = [r,g,b]

        if (r == 214 and g == 185) and (b == 153 or b == 150):
            #flag = 1
            pixel_info[x] = (r, g, b)  # Store the pixel information in the dictionary
            print("Yellow Tile! At x = ", x)
            #win32api.SetCursorPos((x,y))
            time.sleep(0.15)
            

    if pixel_info:  # Check if the dictionary is not empty
        print("Stored pixel information:", pixel_info)

    if notes[-1] == 1196:  # Check if the last note is reached
        print("Last note reached")
        time.sleep(2.0)


    # Iterate through each object to see if it matches the samples color
    for i, objectColor in enumerate(noteColors):
        isNote = i < len(noteColors) - 1 
        objectColorDelta = sum(list(map(abs, list(map(sub, objectColor, rgb)))))
        objectColorDelta += objectColorDeltaShifts[i]
        
        if objectColorDelta <= maxObjectColorDelta:
            if isNote: objects = noteCollection
            appendObject = True

    
    return noteCollection


# TODO: Make into function
# 
while keyboard.is_pressed('q') == False:
    pic = pyautogui.screenshot(region=(300, 170, 1000, 60)) # region = (left, top, width, and height)
    width, height = pic.size
    
    pixel_info = {}  # Create an empty dictionary to store pixel information


    for x in notes:
        #print(x)
        r, g, b = pic.getpixel((x - 300, 25))

        if (r == 214 and g == 185) and (b == 153 or b == 150):
            #flag = 1
            pixel_info[x] = (r, g, b)  # Store the pixel information in the dictionary
            print("Yellow Tile! At x = ", x)
            #win32api.SetCursorPos((x,y))
            time.sleep(0.15)
            

    if pixel_info:  # Check if the dictionary is not empty
        print("Stored pixel information:", pixel_info)

    if notes[-1] == 1196:  # Check if the last note is reached
        print("Last note reached")
        time.sleep(2.0)

    find = locateNotes()
    print(find)




# X-location of notes
notes = [452, 511, 528, 542, 558, 587, 601, 616, 632, 663, 694, 710, 727, 742, 760, # X-Coords of all note drops (middle pixel)
         777, 807, 818, 847, 862, 881, 893, 925, 962, 990, 1004, 1032, 1072, 1085, 
         1116, 1154, 1181, 1196]


notes_list = [
    ("A2", "NA"), ("A2#", 452), ("B2", "NA"), ("C2", 511), ("C2#", 528),
    ("D2", 542), ("D2#", 558), ("E2", "NA"), ("F2", 587), ("F2#", 601),
    ("G2", 616), ("G2#", 632), ("A3", "NA"), ("A3#", 663), ("B3", "NA"),
    ("C3", 694), ("C3#", 710), ("D3", 727), ("D3#", 742), ("E3", 760),
    ("F3", 777), ("F3#", "NA"), ("G3", 807), ("G3#", 818),
    # ⌄--------⌄    ⌄--------⌄    ⌄--------⌄  Middle C Octave  ⌄--------⌄    ⌄--------⌄    ⌄--------⌄
    ("A", "NA"), ("A#", 847), ("B", 862), ("C", 881), ("C#", 893), ("D", "NA"), ("D#", 925), ("E", "NA"), ("F", 962), ("F#", "NA"), ("G", 990), ("G#", 1004), 
    ("A5", "NA"), ("A5#", 1032), ("B5", "NA"), ("C5", 1072), 
    ("C5#", 1085), ("D5#", 1116), ("E5", "NA"), ("F5", 1154), 
    ("F5#", "NA"), ("G5", 1181), ("G5#", 1196)
] # Size = 47

note_list = [
    ("A2#", 452), ("C2", 511), ("C2#", 528), ("D2", 542), ("D2#", 558), 
    ("F2", 587), ("F2#", 601), ("G2", 616), ("G2#", 632), ("A3#", 663),
    ("C3", 694), ("C3#", 710), ("D3", 727), ("D3#", 742), ("E3", 760),
    ("F3", 777), ("G3", 807), ("G3#", 818), ("A#", 847), ("B", 862), 
    ("C", 881), ("C#", 893), ("D#", 925), ("F", 962), ("G", 990),
    ("G#", 1004), ("A5#", 1032), ("C5", 1072), ("C5#", 1085), 
    ("D5#", 1116), ("F5", 1154), ("G5", 1181), ("G5#", 1196)
]



# Notes overlap so want to take the center coordinates
# RGB Color: (214, 185, 150) , 255)
# HEX Code: D6B996

# Y: 165
# Black Key Length: 419 - 439 = 20 (mid: +10)
# White Key Length: 1057 - 1086 = 29 (mid: +14)

#[579,844,881,893,925,962,990,1004,1036,1072,1085,1116,1154,1181,1196]

# A2 - ---
# A2# -  (center: 452)
# B2 - ---
# C2 -  (center: 511)
# C2# -  (center: 528)
# D2 - (center: 542)
# D2# - center: 558
# E2 - (center: 572)---
# F2 - (center: 587)
# F2# - (center: 601)---
# G2 - (center: 616)
# G2# - (center: 632)
# A3 - ---
# A3# -  (center: 663)
# B3 - ---
# C3 -  (center: 694)
# C3# -  (center: 710)
# D3  - (center: 727)
# D3# - (center: 742)
# E3 - (center: 760)
# F3 - (center: 777)
# F3# - ---
# G3 - (center: 807)
# G3# - (center: 818)
# A - ---
# A# - 834 (center: 848)
# B - (center: 862)---
# Middle C - 865 (center: 881)
# C# - 883 (center: 893)
# D - 
# D# - 915 (center: 925)
# E - ---
# F - 948 (center: 962)
# F# - ---
# G - 976 (center: 990)
# G# - 994 (center: 1004)
# A5 - 
# A5# - 1023 (center: 1032)
# B5 - 
# C5 - 1058 (center: 1072)
# C5# - 1075 (center: 1085)
# D5# - 1106 (center: 1116)
# E5 - 
# F5 - 1140 (center: 1154)
# F5# - 
# G5 - 1167 (center: 1181)
# G5# - 1186 (center: 1196)