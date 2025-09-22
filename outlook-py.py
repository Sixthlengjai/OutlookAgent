import pyautogui
import time
import subprocess

short_cut_keys = {
  'Mail': ['command', '1'],
  'Calendar': ['command', '2'],
  'Contacts': ['command', '3']
}

# pyautogui.hotkey(['command', 'space'])
# pyautogui.move(400, 0)
pyautogui.hotkey(['command', 'space'])

def open_outlook():
  subprocess.Popen(['open', '-a', 'Microsoft Outlook'])
  time.sleep(5)

def open_session(session):
  open_outlook()
  key = short_cut_keys[session]
  if key is not None:
    pyautogui.hotkey(*key)

# open_session('Contacts')