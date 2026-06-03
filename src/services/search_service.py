from models import db
from sqlalchemy import or_

class SearchService:
    @staticmethod
    def search_providers(filters, user_id=None):
        query = UserProfile.query.join(Service)
        
        if filters.get('location'):
            query = query.filter(UserProfile.location.ilike(f"%{filters['location']}%"))
            
        if filters.get('service_type'):
            query = query.filter(Service.type == filters['service_type'])
            
        results = query.all()
        
        # Log search
        search_history = SearchHistory(
            user_id=user_id,
            query=str(filters),
            filters=filters,
            results_count=len(results)
        )
        db.session.add(search_history)
        db.session.commit()
        
        return results