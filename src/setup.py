from flask.cli import FlaskGroup
from app import create_app
import os
import psycopg2

app = create_app()
cli = FlaskGroup(app)

def setup_dev():
    """Setup development environment"""
    try:
        # Connect and reset database
        conn = psycopg2.connect(
            dbname='postgres',
            user='postgres',
            password='postgres',
            host='localhost'
        )
        conn.autocommit = True
        cur = conn.cursor()
        
        # Reset database
        cur.execute("DROP DATABASE IF EXISTS marketplace")
        cur.execute("CREATE DATABASE marketplace")
        
        # Close connection
        cur.close()
        conn.close()
        
        print("Database reset complete")
        return True
        
    except Exception as e:
        print(f"Error setting up development environment: {e}")
        return False

if __name__ == '__main__':
    setup_dev()