from pymongo import MongoClient

# Connect
client = MongoClient("mongodb://localhost:27017/")
db = client['university_events']
events = db.events.find()

print("\n--- DATABASE CONTENTS ---")
for doc in events:
    print(doc)
print("-------------------------")