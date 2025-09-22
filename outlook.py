import os
import imaplib
import email
import json
from itertools import chain

class FilterParams:
  def __init__(self):
    self.DateRange = {}
    self.Title = ""
    self.Body = ""
    self.Sender = ""

class Outlook:
  def __init__(self, username, password, imap_server, smtp_server):
    self.username = username
    self.password = password
    self.login_attempt = 0
    self.imaplib = None
    self.imap = None
    self.imap_server = imap_server
    self.imap_port = 993
    self.smtp_server = smtp_server
    self.smtp_port = 587
  
  def login(self):
    login_attempt = 0
    while True:
      try:
        self.imap = imaplib.IMAP4_SSL(self.imap_server, self.imap_port)
        r, d = self.imap.login(self.username, self.password)
        assert r == 'OK', 'login failed: %s' % str (r)
        print(f"Signed in as {self.username}")
        return
      except Exception as err:
        print(err)
        login_attempt += 1
        if login_attempt < 3:
          continue
        assert False, 'login failed'
  
  def logout(self):
    return self.imap.logout()
  
  def list_email(self):
    return self.imap.list()
  
  def inbox(self):
    return self.imap.select("Inbox")

  def junk(self):
    return self.imap.select("Junk")
  
  def filter(self):
    ...
  
  def get_messages(self):
    self.imap.select("Inbox")
    typ, data = self.imap.search(None, '(UNSEEN SUBJECT "%s")')
    for num in data[0].split():
      typ, data = self.imap.fetch(num, '(RFC822)')
      msg = email.message_from_string(data[0][1])
      yield msg
  
  
  def search(self, criteria, uid_max):
    def search_string(uid_max, criteria):
      c = list(map(lambda t: (t[0], '"'+str(t[1])+'"'), criteria.items())) + [('UID', '%d:*' % (uid_max+1))]
      return '(%s)' % ' '.join(chain(*c))
    
    self.imap.select("Inbox")
    search_str = search_string(uid_max, criteria)
    result, data = self.imap.uid('SEARCH', None, search_str)
    uids = [int(s) for s in data[0].split()]
    if uids:
      uid_max = max(uids)
    
    print(uids)
    
    for uid in uids:
      # Have to check again because Gmail sometimes does not obey UID criterion.
      # if uid > uid_max:
      if True:
        result, data = self.imap.uid('fetch', str(uid), '(RFC822)')
        for response_part in data:
          if isinstance(response_part, tuple):
            #message_from_string can also be use here
            print(email.message_from_bytes(response_part[1])) #processing the email here for whatever
          uid_max = uid

is_imap = False

username = 'sunnylee2208@gmail.com'
# password = 'W9GLY-S4E6P-VZDYV-H24YM-RGRV5'
password = 'asfyesadqoyqfpom'
# imap_server = "imap-mail.outlook.com" if is_imap else "outlook.office365.com"
# smtp_server = "smtp-mail.outlook.com" if is_imap else "smtp.office365.com"
imap_server = "imap.gmail.com"
smtp_server = ""

outlook = Outlook(username, password, imap_server, smtp_server)
outlook.login()
criteria = {'SUBJECT': "Application for Backend Developer (Semester Job)"}
outlook.search(criteria, 1)
outlook.logout()