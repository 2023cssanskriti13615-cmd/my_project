import subprocess
import time
import pyautogui

def run_calculator_bot(calculation):

    subprocess.Popen("calc.exe")

    time.sleep(2)

    pyautogui.write(calculation)

    pyautogui.press("enter")