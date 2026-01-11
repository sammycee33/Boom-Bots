from pyautogui import *
import pyautogui
import time, keyboard, math, csv
import random, win32api, win32con
from operator import add, sub

from NoteConverter import *


# Region: (Left, Top, Width, Height) = (300, 170, 1000, 60)
# RGB Color: (214, 185, 150 or 153)
# Song bpm = 200 (3.33 bps)
# Song time sig = 9/8
# About 12 seconds of runtime
# 100/12 = 8.33 iterations per second


NoteLocations = [
        452, 511, 528, 542, 558, 587, 601, 616, 632, 663, 694, 
        710, 727, 742, 760, 777, 807, 818, 847, 862, 881, 893,
        925, 962, 990, 1004, 1032, 1072, 1085, 1116, 1154, 1181, 1196
]

# Name of notes and their coordinate pairs
Notes_List = [
    ("A2#", 452), ("C2", 511), ("C2#", 528), ("D2", 542), ("D2#", 558), 
    ("F2", 587), ("F2#", 601), ("G2", 616), ("G2#", 632), ("A3#", 663),
    ("C3", 694), ("C3#", 710), ("D3", 727), ("D3#", 742), ("E3", 760),
    ("F3", 777), ("G3", 807), ("G3#", 818), ("A#", 847), ("B", 862), 
    ("C", 881), ("C#", 893), ("D#", 925), ("F", 962), ("G", 990),
    ("G#", 1004), ("A5#", 1032), ("C5", 1072), ("C5#", 1085), 
    ("D5#", 1116), ("F5", 1154), ("G5", 1181), ("G5#", 1196)
]

notesize = len(NoteLocations)
#print(len(notes))


# Wait for the song to start:
time.sleep(2.5)


# Function: Locate the falling Notes in marked region
# Returns: # of iterations and notes collected at each iteration
def locateNotes(notes, note_list):

    
    bpm = []  # Track iteration
    stanza = []  # Track notes found in each iteration

    width, height = 1000, 60  # Screenshot dims
    t = 0

    while not keyboard.is_pressed('q') and t < 100:
        pic = pyautogui.screenshot(region=(300, 170, 1000, 60)) # region = (left, top, width, and height)
        width, height = pic.size
        
        notes_found = []  # Store notes found in current iteration

        for x in notes:
            r, g, b = pic.getpixel((x - 300, 25))

            # Check if the pixel color falls within the specified ranges
            if (180 <= r <= 235) and (120 <= g <= 225) and (120 <= b <= 200):
                notes_found.append(x)  # Add the x-coordinate of the note to notes_found
                print("Yellow Tile! At x =", x)
                time.sleep(0.05)

        #if notes_found:  # If notes were found in this iteration
        bpm.append(len(bpm) + 1)  # Increment the iteration counter
        stanza.append(notes_found)  # Add the list of notes found to stanza

        print("Iteration:", len(bpm))
        print("Notes found:", notes_found)
        print("bpm:", bpm)
        print("stanza:", stanza)
        print()

        if notes[-1] == 1196:  # Check if the last note is reached
            print("Last note reached")
            #print(notes_list[1][1])
            t += 1
            #time.sleep(0.25)
            time.sleep(0.05)

    return bpm, stanza

# Function: Change note locations from stanza list to letters from Notes_List
# About 12 seconds of runtime
# 100/12 = 8.33 iterations per second
def readNotes(stanzas, note_list):
    translated_notes = stanzas

    i = 0
    for b in stanzas:
        ns = len(b)
        if ns == 0:
            translated_notes[i] = b
            i += 1
        else:
            r=0
            for bi in range(ns):
                for n in note_list:
                    if n[1] == b[r]:
                        translated_notes[i][r] = n[0]
                r += 1
            i += 1

    # Remove empty notes []
    j=0
    for n in translated_notes:
        if len(n) == 0:
            translated_notes[j] = ""
        j += 1

    return translated_notes



# Call the functions and write them to files
bpm, stanza = locateNotes(NoteLocations, Notes_List)
notes_translated = readNotes(stanza, Notes_List)

print(notes_translated)

# Write bpm to a file
with open("bpm.txt", "w") as file:
    for item in bpm:
        file.write("%s\n" % item)
    print("BPM File saved!")

# Write stanza to a file
with open("stanza.txt", "w") as file:
    for item in stanza:
        file.write("%s\n" % item)
    print("Stanza File saved!")


# Write translated_notes to a file
with open("translated_notes.txt", "w") as file:
    for note in notes_translated:
        file.write("%s\n" % note)
    print("Translated_Notes File saved!")


npm = convert(stanza)
#print(npm)

# Print outputs info
print("\nFull Loop Results:", len(bpm), " iterations completed.\n")
#print("bpm:", bpm)
#print("stanza:", stanza)
print("translated notes:", notes_translated)
print("Converted notes: ", npm)
print()










############################################################
                        # Notes #
############################################################

# Notes overlap so want to take the center coordinates
# RGB Color: (214, 185, 150) , 255)
# HEX Code: D6B996

# Region: (Left, Top, Width, Height) = (300, 170, 1000, 60)
#    (  Left-Right  ) --> [ x = 300-1300 ]  [ y=170-230 ]
# Y: 165 or 170
# Black Key Length: 419 - 439 
#    = 20 (middle: +10)
# White Key Length: 1057 - 1086 
#    = 29 (middle: +14)

#[579,844,881,893,925,962,990,1004,1036,1072,1085,1116,1154,1181,1196]

# Numbers in notes that are not in notes_list: [555, 579, 742, 844, 1033, 1085, 1116, 1154, 1181]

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