import os
import base64
from email.mime.text import MIMEText

from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from google.auth.transport.requests import Request

# 🔐 Gmail scope
SCOPES = ['https://www.googleapis.com/auth/gmail.modify']

# 🌍 Global state (Jarvis memory)
gmail_service = None
last_thread_id = None
last_sender = None


# =========================
# 🔑 AUTHENTICATION
# =========================
def authenticate_gmail():
    global gmail_service

    creds = None

    # Load existing token
    if os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)

    # If invalid → re-auth
    if not creds or not creds.valid:
        try:
            if creds and creds.expired and creds.refresh_token:
                creds.refresh(Request())
            else:
                raise Exception("Force re-auth")

        except:
            # 🔥 Auto fix for invalid_grant
            if os.path.exists('token.json'):
                os.remove('token.json')

            flow = InstalledAppFlow.from_client_secrets_file(
                'credentials.json', SCOPES
            )
            creds = flow.run_local_server(port=0)

        # Save token
        with open('token.json', 'w') as token:
            token.write(creds.to_json())

    gmail_service = build('gmail', 'v1', credentials=creds)
    return gmail_service


# =========================
# 📥 READ EMAIL
# =========================
def get_latest_unread_email():
    global gmail_service, last_thread_id, last_sender

    if gmail_service is None:
        authenticate_gmail()

    results = gmail_service.users().messages().list(
        userId='me',
        labelIds=['UNREAD'],
        maxResults=1
    ).execute()

    messages = results.get('messages', [])

    if not messages:
        return "No unread emails."

    msg = gmail_service.users().messages().get(
        userId='me',
        id=messages[0]['id'],
        format='full'
    ).execute()

    # Store thread ID
    last_thread_id = msg['threadId']

    # Extract headers
    headers = msg['payload']['headers']
    for header in headers:
        if header['name'] == 'From':
            last_sender = header['value']

    snippet = msg.get('snippet', '')

    return snippet


# =========================
# 🤖 GENERATE REPLY
# =========================
def generate_reply(email_text):
    reply = f"""Hello,

Thank you for your email.

Regarding your message:
"{email_text}"

I will get back to you shortly.

Best regards,  
Mihir
"""
    return reply


# =========================
# 📤 SEND EMAIL
# =========================
def send_email(reply_text):
    global gmail_service, last_thread_id, last_sender

    if gmail_service is None:
        authenticate_gmail()

    if not last_sender:
        return "No recipient found."

    message = MIMEText(reply_text)

    message['to'] = last_sender
    message['subject'] = 'Re: Your Email'

    raw = base64.urlsafe_b64encode(message.as_bytes()).decode()

    body = {
        'raw': raw,
        'threadId': last_thread_id
    }

    gmail_service.users().messages().send(
        userId='me',
        body=body
    ).execute()

    return "Reply sent successfully ✅"


# =========================
# 📦 EXPORTS (IMPORTANT)
# =========================
__all__ = [
    "authenticate_gmail",
    "get_latest_unread_email",
    "generate_reply",
    "send_email"
]