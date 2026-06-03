import locust
from locust import HttpUser, task, between

class MarketplaceUser(HttpUser):
    wait_time = between(1, 5)
    
    @task
    def browse_services(self):
        self.client.get("/api/services")
    
    @task
    def search_services(self):
        self.client.get("/api/services/search?q=cleaning")