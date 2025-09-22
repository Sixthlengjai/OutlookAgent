username = 'sunnylee2208@gmail.com'
# password = 'W9GLY-S4E6P-VZDYV-H24YM-RGRV5'
password = 'asfyesadqoyqfpom'
# imap_server = "imap-mail.outlook.com" if is_imap else "outlook.office365.com"
# smtp_server = "smtp-mail.outlook.com" if is_imap else "smtp.office365.com"
imap_server = "imap.gmail.com"
imap_port = 993
criteria = {'SUBJECT': "Application for Backend Developer (Semester Job)"}
uid_max = 0
filter_email(username, password, imap_server, imap_port, criteria, uid_max)