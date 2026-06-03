from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from datetime import datetime, timezone

SCOPES = ['https://www.googleapis.com/auth/calendar']

class CalendarService:
    def __init__(self, credentials):
        self.service = build('calendar', 'v3', credentials=credentials)

    def sync_availability(self, provider_id, start_date, end_date):
        try:
            events = self.service.events().list(
                calendarId='primary',
                timeMin=start_date.isoformat() + 'Z',
                timeMax=end_date.isoformat() + 'Z'
            ).execute()

            return [self._convert_event(event) for event in events.get('items', [])]
        except Exception as e:
            raise ValueError(f"Calendar sync error: {str(e)}")

    def create_booking_event(self, booking):
        event = {
            'summary': f'Booking with {booking.client.name}',
            'start': {'dateTime': booking.start_time.isoformat()},
            'end': {'dateTime': booking.end_time.isoformat()}
        }
        return self.service.events().insert(
            calendarId='primary',
            body=event
        ).execute()