import subprocess

def open_outlook():
    try:
        # Command to open Microsoft Outlook on macOS
        subprocess.Popen(['open', '-a', 'Microsoft Outlook'])
        print("Microsoft Outlook opened successfully.")
    except Exception as e:
        print(f"An error occurred: {e}")

# Call the function to open Outlook
open_outlook()