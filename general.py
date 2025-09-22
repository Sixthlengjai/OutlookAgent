import subprocess

def run_applescript(script):
    """Executes the given AppleScript and returns the output."""
    process = subprocess.run(["osascript", "-e", script], capture_output=True, text=True)
    return process.stdout.strip()

def search_emails(keyword):
    """Search for emails containing the specified keyword."""
    apple_script = f'''
    tell application "Microsoft Outlook"
        activate
        delay 2
        set searchResults to search inbox for "{keyword}"
        set resultList to ""
        
        if (count of searchResults) = 0 then
            return "No emails found containing: {keyword}"
        else
            repeat with eachMessage in searchResults
                set resultList to resultList & (subject of eachMessage) & " from " & (sender of eachMessage) & return
            end repeat
            return "Found emails:\n" & resultList
        end if
    end tell
    '''
    return run_applescript(apple_script)

def sort_emails_by_date():
    """Sort emails in the inbox by date."""
    apple_script = '''
    tell application "Microsoft Outlook"
        set inboxMessages to messages of inbox
        set sortedMessages to sort inboxMessages by date received
        return "Emails sorted by date."
    end tell
    '''
    
    subprocess.run(['open', '-a', 'Microsoft Outlook'])
    return run_applescript(apple_script)

def flag_email(subject):
    """Flag an email with the specified subject."""
    apple_script = f'''
    tell application "Microsoft Outlook"
        activate
        delay 2
        set foundMessages to messages of inbox whose subject is "{subject}"
        repeat with eachMessage in foundMessages
            set flag status of eachMessage to flagged
        end repeat
        return "Flagged emails with subject: {subject}"
    end tell
    '''
    subprocess.run(['open', '-a', 'Microsoft Outlook'])
    return run_applescript(apple_script)

def delete_email(subject):
    """Delete an email with the specified subject."""
    apple_script = f'''
    tell application "Microsoft Outlook"
        activate
        delay 2
        set foundMessages to messages of inbox whose subject is "{subject}"
        repeat with eachMessage in foundMessages
            delete eachMessage
        end repeat
        return "Deleted emails with subject: {subject}"
    end tell
    '''
    return run_applescript(apple_script)

if __name__ == "__main__":
    # Example usage:
    # print(search_emails("Apple"))  # Search for emails containing "Apple"
    # print(sort_emails_by_date())    # Sort emails by date
    print(flag_email("Meeting"))     # Flag emails with subject "Meeting"
    # print(delete_email("Old Email")) # Delete emails with subject "Old Email"