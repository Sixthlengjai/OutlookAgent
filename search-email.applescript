-- Open Microsoft Outlook
tell application "Microsoft Outlook"
    activate
end tell

-- Prompt user for the search term
set searchTerm to text returned of (display dialog "Enter the keyword to search for in Outlook:" default answer "")

-- Perform the search
tell application "Microsoft Outlook"
    set searchResults to search inbox for searchTerm
end tell

-- Notify the user about the search results
if (count of searchResults) = 0 then
    display dialog "No emails found containing: " & searchTerm
else
    set messageList to ""
    
    -- Create a list of found messages
    repeat with eachMessage in searchResults
        set messageList to messageList & (subject of eachMessage) & " from " & (sender of eachMessage) & return
    end repeat
    
    -- Show the found messages
    display dialog "Found emails:" & return & messageList
end if