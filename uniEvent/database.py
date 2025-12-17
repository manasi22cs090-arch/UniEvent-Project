from pymongo import MongoClient
import sys

# -------------------------------------------------------------------------
# LOCAL DATABASE CONNECTION (Offline Mode)
# -------------------------------------------------------------------------
# This connects to the MongoDB Server running on your own laptop.
CONNECTION_STRING = "mongodb://localhost:27017/"

def get_database():
    try:
        # Connect directly to localhost
        client = MongoClient(CONNECTION_STRING)
        
        # Create/Connect to the database
        db = client['university_events']
        
        # Test connection
        client.admin.command('ping') 
        print("✅ Connected to LOCAL Database Successfully!")
        
        return db

    except Exception as e:
        print("\n❌ CONNECTION FAILED")
        print(f"Error: {e}")
        print("1. Did you install MongoDB Community Server?")
        print("2. Is the MongoDB service running in Task Manager?")
        sys.exit(1)