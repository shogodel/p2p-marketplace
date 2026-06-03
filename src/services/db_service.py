from sqlalchemy import create_engine
from sqlalchemy.pool import QueuePool

def setup_db_pool(app):
    engine = create_engine(
        app.config['DATABASE_URL'],
        poolclass=QueuePool,
        pool_size=100,
        max_overflow=10,
        pool_timeout=30
    )
    return engine