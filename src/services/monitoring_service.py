from prometheus_flask_exporter import PrometheusMetrics

def setup_monitoring(app):
    metrics = PrometheusMetrics(app)
    
    # Database connection metrics
    metrics.info('db_pool_size', 'Database connection pool size')
    
    # Redis connection metrics
    metrics.info('redis_connections', 'Active Redis connections')