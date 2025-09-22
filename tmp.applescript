tell application "Microsoft Outlook"
  activate
  delay 2  -- Wait for Outlook to open
  set searchResults to search inbox for "Apple"
  
  if (count of searchResults) = 0 then
      display dialog "No emails found containing: Apple"
  else
      set messageList to ""
      repeat with eachMessage in searchResults
          set messageList to messageList & (subject of eachMessage) & " from " & (sender of eachMessage) & return
      end repeat
      display dialog "Found emails:" & return & messageList
  end if
end tell