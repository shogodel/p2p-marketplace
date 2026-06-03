import pytest
from datetime import datetime, timedelta

def test_create_booking(client, provider_data, auth_headers):
    # Arrange
    service = provider_data['service']
    
    # Act
    response = client.post('/api/bookings', 
        json={
            'service_id': service.id,
            'start_time': (datetime.now() + timedelta(days=1)).isoformat()
        },
        headers=auth_headers
    )
    
    # Assert
    assert response.status_code == 201
    assert response.json['service_id'] == service.id