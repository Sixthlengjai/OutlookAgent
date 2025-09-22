import subprocess

def open_outlook_and_create_email(to_email, subject, body):
    try:
        # AppleScript command to create a new email in Outlook
        apple_script = f'''
        tell application "Microsoft Outlook"
            set newMessage to make new outgoing message with properties {{subject:"{subject}", content:"{body}"}}
            make new recipient at newMessage with properties {{email address:{{address:"{to_email}"}}}}
            activate
            open newMessage
        end tell
        '''
        
        # Execute the AppleScript
        subprocess.run(['osascript', '-e', apple_script])
        print("Outlook opened and email session created successfully.")
    except Exception as e:
        print(f"An error occurred: {e}")

# Example usage
open_outlook_and_create_email('recipient@example.com', 'Test Subject', 'This is a test email body.')