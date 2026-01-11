import keyboard
import pyautogui

from PianoTiles2 import *

appTitle = "Piano Music Note Grabber"
appRunning = True

def init():
    global appRunning

    if pyautogui.confirm(
        text="A barely functional AI Note Grabber for Piano (2024)\n\n"
            "  Keybinds:\n    1. Escape - Exit program\n    2. P - Pause program",
        title=appTitle,
        buttons=("Begin", "Cancel")
    ) != "Begin":
        appRunning = False
        return

    pyautogui.FAILSAFE = False
  
def update():
    # Continously run application until escape is pressed
    while not keyboard.is_pressed("escape") and appRunning:
        # Pause application when p key is pressed
        if (keyboard.is_pressed('p') & 
            pyautogui.confirm(
                text="Application paused...",
                title=appTitle,
                buttons=("Unpause", "Exit")
             )) != "Unpause":
                break
    bpm, stanza = locateNotes(NoteLocations, Notes_List)
    notes_translated = readNotes(stanza, Notes_List)
    print(notes_translated)
    npm = convert(stanza)
    print(npm)



if __name__ == "__main__":
    init()
    update()


