import base64
import re
from email.mime.text import MIMEText
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


class GmailService:
    """Service class for Gmail API operations"""

    def __init__(self, credentials_dict):
        """Initialize Gmail service with OAuth credentials"""
        creds = Credentials(
            token=credentials_dict['token'],
            refresh_token=credentials_dict.get('refresh_token'),
            token_uri=credentials_dict.get('token_uri'),
            client_id=credentials_dict.get('client_id'),
            client_secret=credentials_dict.get('client_secret'),
            scopes=credentials_dict.get('scopes')
        )
        self.service = build('gmail', 'v1', credentials=creds)

    def get_user_email(self):
        """Get the authenticated user's email address"""
        try:
            profile = self.service.users().getProfile(userId='me').execute()
            return profile.get('emailAddress')
        except HttpError as error:
            print(f'An error occurred: {error}')
            return None

    def fetch_emails(self, max_results=500, days_back=365):
        """
        Fetch emails from the last specified days

        Args:
            max_results: Maximum number of emails to fetch
            days_back: Number of days to look back

        Returns:
            List of email message objects
        """
        try:
            # Query for emails from the last year
            query = f'newer_than:{days_back}d'

            # Get message IDs
            results = self.service.users().messages().list(
                userId='me',
                q=query,
                maxResults=max_results
            ).execute()

            messages = results.get('messages', [])

            if not messages:
                return []

            # Fetch full message details
            email_list = []
            for i, msg in enumerate(messages):
                try:
                    message = self.service.users().messages().get(
                        userId='me',
                        id=msg['id'],
                        format='full'
                    ).execute()
                    email_list.append(message)

                    # Progress indicator
                    if (i + 1) % 50 == 0:
                        print(f"Fetched {i + 1} emails...")

                except HttpError as error:
                    print(f'Error fetching message {msg["id"]}: {error}')
                    continue

            return email_list

        except HttpError as error:
            print(f'An error occurred: {error}')
            return []

    def parse_email(self, message):
        """
        Parse email message to extract relevant information

        Returns:
            Dict with email details
        """
        headers = message['payload']['headers']

        # Extract headers
        subject = ''
        sender = ''
        date = ''

        for header in headers:
            if header['name'] == 'Subject':
                subject = header['value']
            elif header['name'] == 'From':
                sender = header['value']
            elif header['name'] == 'Date':
                date = header['value']

        # Extract body
        body = self._get_email_body(message['payload'])

        return {
            'id': message['id'],
            'subject': subject,
            'sender': sender,
            'date': date,
            'body': body,
            'snippet': message.get('snippet', '')
        }

    def _get_email_body(self, payload):
        """Extract email body from payload"""
        body = ''

        if 'parts' in payload:
            for part in payload['parts']:
                if part['mimeType'] == 'text/plain':
                    if 'data' in part['body']:
                        body = base64.urlsafe_b64decode(
                            part['body']['data']
                        ).decode('utf-8', errors='ignore')
                        break
                elif part['mimeType'] == 'text/html' and not body:
                    if 'data' in part['body']:
                        body = base64.urlsafe_b64decode(
                            part['body']['data']
                        ).decode('utf-8', errors='ignore')
        elif 'body' in payload and 'data' in payload['body']:
            body = base64.urlsafe_b64decode(
                payload['body']['data']
            ).decode('utf-8', errors='ignore')

        return body

    def send_email(self, to, subject, body):
        """
        Send an email

        Args:
            to: Recipient email address
            subject: Email subject
            body: Email body (HTML supported)
        """
        try:
            message = MIMEText(body, 'html')
            message['to'] = to
            message['subject'] = subject

            raw = base64.urlsafe_b64encode(message.as_bytes()).decode()
            send_message = {'raw': raw}

            result = self.service.users().messages().send(
                userId='me',
                body=send_message
            ).execute()

            return result

        except HttpError as error:
            print(f'An error occurred: {error}')
            return None
