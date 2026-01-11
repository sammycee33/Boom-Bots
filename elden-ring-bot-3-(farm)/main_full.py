import time
#import pyautogui
# from helpers.autopy_helpers import AutopyHelpers
import win32con
from helpers.win32_helpers import Win32Helpers

class Bot():
    def __init__(self):
        self.elden_ring_window = Win32Helpers.get_window('ELDEN RING™')

        # self.rest_palace_ledge = [
        #     AutopyHelpers.get_bitmap('assets/rest_palace_ledge.png')
        # ]

    def run_to_point(self):
        if not self.check_window():
            return False
        Win32Helpers.pressAndHold("f")
        time.sleep(0.5)
        Win32Helpers.press("q")
        Win32Helpers.release("f")
        time.sleep(3.0)
        #Win32Helpers.pressAndHold("f")
        #time.sleep(0.5)
        #Win32Helpers.press("e")
        #Win32Helpers.release("f")
        #time.sleep(3.0)
        Win32Helpers.pressAndHold("w")
        time.sleep(0.5)
        Win32Helpers.press("spacebar")
        time.sleep(0.1)
        Win32Helpers.press("spacebar")
        time.sleep(6.5)
        Win32Helpers.release("w")
        time.sleep(0.4)

        # Target & shoot mob (1/9)
        Win32Helpers.press("tab")
        time.sleep(0.2)
        Win32Helpers.click_mouse(600, 500)
        time.sleep(2.4)
        # Target & shoot mob (2/9)
        Win32Helpers.press("tab")
        time.sleep(0.2)
        Win32Helpers.click_mouse(600, 500)
        time.sleep(2.0)
        # Target & shoot mob (3/9)
        Win32Helpers.press("tab")
        time.sleep(0.3)
        Win32Helpers.pressAndHold("y")
        time.sleep(2.1)
        Win32Helpers.release("y")
        time.sleep(1.5)

        # Go to next mob (4/9)
        Win32Helpers.pressAndHold("w")
        time.sleep(1.6)
        Win32Helpers.release("w")
        time.sleep(0.1)
        Win32Helpers.pressAndHold("w","a")
        time.sleep(0.6)
        Win32Helpers.release("w","a")
        time.sleep(0.2)
        Win32Helpers.pressAndHold("w")
        time.sleep(2.8)
        Win32Helpers.release("w")
        time.sleep(0.1)

        # Target & shoot mob (4/9) then drink
        Win32Helpers.press("tab")
        time.sleep(0.4)
        Win32Helpers.pressAndHold("y")
        time.sleep(2.2)
        Win32Helpers.release("y")
        time.sleep(1.5)
        Win32Helpers.press("r")
        time.sleep(2.0)

        # Go to next mob (5/9)
        Win32Helpers.pressAndHold("w","a")
        time.sleep(0.9)
        Win32Helpers.release("w","a")
        time.sleep(0.2)
        Win32Helpers.pressAndHold("w","d")
        time.sleep(0.4)
        Win32Helpers.release("w","d")
        time.sleep(0.1)
        Win32Helpers.pressAndHold("w")
        time.sleep(0.8)
        Win32Helpers.release("w")
        time.sleep(0.1)

        # Shoot to wake up next 2 mobs
        Win32Helpers.click_mouse(600, 500)
        time.sleep(2.0)
        
        # Target and charge shoot first mob (5/9)
        Win32Helpers.press("tab")
        time.sleep(0.2)
        Win32Helpers.pressAndHold("y")
        time.sleep(2.5)
        Win32Helpers.release("y")
        time.sleep(0.9)

        # Move up to target second mob and shoot (6/9)
        Win32Helpers.pressAndHold("w")
        time.sleep(0.3)
        Win32Helpers.release("w")
        #time.sleep(0.1)
        Win32Helpers.press("tab")
        time.sleep(0.2)
        Win32Helpers.click_mouse(600, 500)
        time.sleep(2.0)
        #time.sleep(1.0)

        # Drink and move up (and center) a bit
        Win32Helpers.press("r")
        time.sleep(1.8)
        Win32Helpers.pressAndHold("w","d")
        time.sleep(0.3)
        Win32Helpers.release("w","d")
        time.sleep(0.1)
        Win32Helpers.pressAndHold("w")
        time.sleep(1.4)
        Win32Helpers.release("w")
        time.sleep(0.1)

        # Take out middle mob (7/9) then move up a bit
        Win32Helpers.press("tab")
        time.sleep(0.3)
        Win32Helpers.pressAndHold("y")
        time.sleep(2.1)
        Win32Helpers.release("y")
        time.sleep(1.5)
        Win32Helpers.pressAndHold("w")
        time.sleep(0.8)
        Win32Helpers.release("w")
        time.sleep(0.2)

        # Shoot to wake up last 2 mobs
        Win32Helpers.click_mouse(600, 500)
        time.sleep(2.3)

        # Target first mob and charge shoot (8/9)
        Win32Helpers.press("tab")
        time.sleep(0.3)
        Win32Helpers.pressAndHold("y")
        time.sleep(2.5)
        Win32Helpers.release("y")
        time.sleep(1.2)

        # Target last mob and charge shoot (9/9)
        Win32Helpers.press("tab")
        time.sleep(0.4)
        Win32Helpers.pressAndHold("y")
        time.sleep(2.5)
        Win32Helpers.release("y")
        time.sleep(0.5)
        
        return True

    def run_up_further(self):
        if not self.check_window():
            return False
        Win32Helpers.pressAndHold("spacebar", "w")
        time.sleep(0.2)
        Win32Helpers.release("spacebar", "w")
        time.sleep(0.1)
        return True

    def use_ability(self):
        if not self.check_window():
            return False
        Win32Helpers.press("ctrl")
        time.sleep(0.1)
        return True

    def teleport_back(self):
        if not self.check_window():
            return False
        Win32Helpers.press("g")
        time.sleep(0.5)
        Win32Helpers.press("f")
        time.sleep(0.5)
        Win32Helpers.press("e")
        time.sleep(0.5)
        Win32Helpers.press("e")
        time.sleep(6)
        return True

    def start_session(self):
        Win32Helpers.click_mouse(1000, 500)

    def do_routine(self):
        if not self.teleport_back(): return False
        if not self.run_to_point(): return False
        if not self.use_ability(): return False
        # Doesn't seem to be worth it
        # if not self.run_up_further(): return False
        # if not self.use_ability(): return False
        return True

    def check_window(self):
        activeWindow = Win32Helpers.get_active_window()
        return activeWindow == self.elden_ring_window

    def main(self):
        i = 0
        print("Starting session by clicking in the window")
        # startingWindow = Win32Helpers.get_active_window()
        self.start_session()
        while self.check_window():
            i += 1
            print("Starting iteration " + str(i))
            if not self.do_routine(): break
            time.sleep(8)
        print("Stopped session because we're no longer in the right window")
        return

if __name__ == '__main__':
    bot = Bot()
    bot.main()