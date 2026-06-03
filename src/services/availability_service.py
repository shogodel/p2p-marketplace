from models import db, ProviderAvailability, Booking
from datetime import datetime, timedelta
import pytz

class AvailabilityService:
    @staticmethod
    def set_availability(provider_id, schedules):
        for schedule in schedules:
            availability = ProviderAvailability(
                provider_id=provider_id,
                day_of_week=schedule['day_of_week'],
                start_time=schedule['start_time'],
                end_time=schedule['end_time'],
                timezone=schedule['timezone']
            )
            db.session.add(availability)
        db.session.commit()

    @staticmethod
    def get_available_slots(provider_id, date, duration_minutes=60):
        provider = db.session.query(ProviderAvailability).filter_by(provider_id=provider_id).first()
        local_tz = pytz.timezone(provider.timezone)
        day_of_week = date.weekday()
        
        availabilities = ProviderAvailability.query.filter_by(
            provider_id=provider_id,
            day_of_week=day_of_week,
            is_available=True
        ).all()

        slots = []
        for availability in availabilities:
            current_time = datetime.combine(date, availability.start_time)
            end_time = datetime.combine(date, availability.end_time)
            
            while current_time + timedelta(minutes=duration_minutes) <= end_time:
                if not AvailabilityService._is_slot_booked(
                    provider_id, current_time, duration_minutes
                ):
                    slots.append(current_time)
                current_time += timedelta(minutes=duration_minutes)
        
        return slots

    @staticmethod
    def _is_slot_booked(provider_id, start_time, duration_minutes):
        end_time = start_time + timedelta(minutes=duration_minutes)
        existing_booking = Booking.query.filter(
            Booking.provider_id == provider_id,
            Booking.start_time < end_time,
            Booking.end_time > start_time,
            Booking.status != 'cancelled'
        ).first()
        return existing_booking is not None