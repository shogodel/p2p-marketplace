from flask.cli import FlaskGroup
import psycopg2
from app import create_app
import os
import shutil

app = create_app()
cli = FlaskGroup(app)

def reset_database():
    """Reset database and migrations"""
    try:
        # Connect to postgres to reset database
        conn = psycopg2.connect(
            dbname='postgres',
            user='postgres', 
            password='postgres',
            host='localhost'
        )
        conn.autocommit = True
        cur = conn.cursor()
        
        # Drop and recreate database
        cur.execute("DROP DATABASE IF EXISTS marketplace")
        cur.execute("CREATE DATABASE marketplace")
        
        cur.close()
        conn.close()
        
        # Remove migrations folder if it exists
        migrations_path = os.path.join(os.path.dirname(__file__), 'migrations')
        if os.path.exists(migrations_path):
            shutil.rmtree(migrations_path)
            
        print("Database and migrations reset complete")
        return True
        
    except Exception as e:
        print(f"Error resetting database: {e}")
        return False

if __name__ == '__main__':
    reset_database()