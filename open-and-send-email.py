import subprocess

def open_outlook_and_send_email(to_email, subject, body):
    try:
        # AppleScript command to create a new email in Outlook and send it
        apple_script = f'''
        tell application "Microsoft Outlook"
            set newMessage to make new outgoing message with properties {{subject:"{subject}", content:"{body}"}}
            make new recipient at newMessage with properties {{email address:{{address:"{to_email}"}}}}
            activate
            open newMessage
            delay 2 -- Wait for the window to open
            send newMessage
        end tell
        '''
        
        # Execute the AppleScript
        subprocess.run(['open', '-a', 'Microsoft Outlook'])
        subprocess.run(['osascript', '-e', apple_script])
        print("Outlook opened, email created, and sent successfully.")
    except Exception as e:
        print(f"An error occurred: {e}")

# Example usage
open_outlook_and_send_email('sunnylee2208@gmail.com', 'Test Subject', 'This is a test email body.')