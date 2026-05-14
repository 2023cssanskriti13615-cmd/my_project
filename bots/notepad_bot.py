import pyautogui   # using coordinates
import time        #for sleep 
import subprocess  #open a file cmd prpgram or something

def run_notepad_bot():

    # Open Notepad
    subprocess.Popen("notepad.exe")

    # Wait for Notepad
    time.sleep(2)

    # Type text
    pyautogui.write(
        "Hello! This is my first automation bot project.",
        interval=0.05
    )