import pytest
from services.cache_service import CacheService

def test_cache_operations(app):
    """Test basic cache operations"""
    with app.app_context():
        # Test setting a key
        CacheService.set_key('test_key', 'test_value')
        
        # Test getting a key
        value = CacheService.get_key('test_key')
        assert value == 'test_value'
        
        # Test deleting a key
        CacheService.delete_key('test_key')
        value = CacheService.get_key('test_key')
        assert value is None