from models import db, Booking, User, Service, Payment
from datetime import datetime
from enum import Enum
from typing import Optional, Dict, Any

class BookingStatus(Enum):
    PENDING = 'pending'
    CONFIRMED = 'confirmed'
    COMPLETED = 'completed'
    CANCELLED = 'cancelled'

class BookingService:
    @staticmethod
    def create_booking(user_id: int, service_id: int, booking_data: Dict[str, Any]) -> Optional[Booking]:
        service = Service.query.get_or_404(service_id)
        
        booking = Booking(
            service_id=service_id,
            client_id=user_id,
            provider_id=service.provider_id,
            start_time=datetime.fromisoformat(booking_data['start_time']),
            amount=service.price
        )
        
        db.session.add(booking)
        db.session.commit()
        
        return booking

    @staticmethod
    def confirm_booking(booking_id):
        booking = Booking.query.get_or_404(booking_id)
        booking.status = BookingStatus.CONFIRMED.value
        db.session.commit()
        return booking

    @staticmethod
    def cancel_booking(booking_id, reason=None):
        booking = Booking.query.get_or_404(booking_id)
        if booking.status != BookingStatus.PENDING.value:
            raise ValueError("Cannot cancel non-pending booking")
        booking.status = BookingStatus.CANCELLED.value
        booking.cancellation_reason = reason
        db.session.commit()
        return booking