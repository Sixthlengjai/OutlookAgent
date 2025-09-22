import subprocess

def open_outlook_and_search(keyword):
    # Properly formatted AppleScript to open Outlook and search for the keyword
    apple_script = f'''
    tell application "Microsoft Outlook"
        set searchResults to search inbox "{keyword}"
        activate
        delay 2
    end tell
    '''

    subprocess.run(['open', '-a', 'Microsoft Outlook'])
    subprocess.run(["osascript", "-e", apple_script])


open_outlook_and_search("Apple")