from models import db, Booking, Payment, Service
from datetime import datetime, timedelta
from sqlalchemy import func

class AnalyticsService:
    @staticmethod
    def get_provider_stats(provider_id, start_date=None, end_date=None):
        if not start_date:
            start_date = datetime.now() - timedelta(days=30)
        if not end_date:
            end_date = datetime.now()

        bookings = Booking.query.filter(
            Booking.provider_id == provider_id,
            Booking.created_at.between(start_date, end_date)
        ).all()

        total_earnings = sum(b.amount for b in bookings if b.status == 'completed')
        total_bookings = len(bookings)
        completion_rate = len([b for b in bookings if b.status == 'completed']) / total_bookings if total_bookings > 0 else 0

        return {
            'total_earnings': total_earnings,
            'total_bookings': total_bookings,
            'completion_rate': completion_rate
        }

    @staticmethod
    def get_provider_dashboard(provider_id, time_range='month'):
        now = datetime.utcnow()
        if time_range == 'month':
            start_date = now - timedelta(days=30)
        elif time_range == 'week':
            start_date = now - timedelta(days=7)
        
        bookings = Booking.query.filter(
            Booking.provider_id == provider_id,
            Booking.created_at >= start_date
        ).all()

        payments = Payment.query.join(Booking).filter(
            Booking.provider_id == provider_id,
            Payment.created_at >= start_date,
            Payment.status == 'completed'
        ).all()

        return {
            'total_bookings': len(bookings),
            'total_revenue': sum(p.amount for p in payments),
            'booking_completion_rate': len([b for b in bookings if b.status == 'completed']) / len(bookings) if bookings else 0,
            'recent_bookings': [b.to_dict() for b in bookings[-5:]]
        }