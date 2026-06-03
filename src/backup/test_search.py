import pytest
from models import db, SearchHistory, User, UserRole

def test_create_search_history(app):
    with app.app_context():
        # Create test user
        user = User(
            email='test@example.com',
            password='test123',
            role=UserRole.SEEKER
        )
        db.session.add(user)
        db.session.flush()

        # Create search history
        search = SearchHistory(
            user_id=user.id,
            query='test search',
            filters={'type': 'reading'},
            results_count=5
        )
        db.session.add(search)
        db.session.commit()

        # Verify
        saved_search = SearchHistory.query.first()
        assert saved_search is not None
        assert saved_search.query == 'test search'
        assert saved_search.user_id == user.id