from database import get_database
from models import create_event_document
from bson.objectid import ObjectId

db = get_database()
events_col = db["events"]

# --- 1. CREATE (Admin) ---
def add_event():
    print("\n--- ADD NEW EVENT ---")
    club = input("Club Name: ")
    title = input("Event Title: ")
    date = input("Date (YYYY-MM-DD): ")
    loc = input("Location: ")
    cap = int(input("Capacity: "))
    
    event_data = create_event_document(club, title, date, loc, cap)
    events_col.insert_one(event_data)
    print("✅ Event created successfully!")

# --- 2. READ (Student) ---
def view_events():
    print("\n--- UPCOMING EVENTS ---")
    # Find all events, sort by date (1 = ascending)
    events = events_col.find().sort("date", 1)
    
    for event in events:
        # We print the ID so users can copy it for registration
        print(f"ID: {event['_id']} | {event['title']} by {event['club_name']} | Date: {event['date'].date()}")

# --- 3. UPDATE (Registration - Array Manipulation) ---
def register_student():
    view_events()
    print("\n")
    event_id = input("Copy/Paste Event ID from above: ")
    student_name = input("Enter your Name/ID: ")

    try:
        # $addToSet adds item to array ONLY if it doesn't exist (prevents duplicates)
        result = events_col.update_one(
            {"_id": ObjectId(event_id)},
            {"$addToSet": {"registered_students": student_name}}
        )
        if result.modified_count > 0:
            print("✅ Registered successfully!")
        else:
            print("⚠️ You are already registered or ID is invalid.")
    except:
        print("❌ Invalid ID format.")

# --- 4. UPDATE (Feedback - Embedding) ---
def leave_feedback():
    view_events()
    event_id = input("\nEnter Event ID to review: ")
    rating = int(input("Rating (1-5): "))
    comment = input("Comment: ")

    review_doc = {"rating": rating, "comment": comment}

    # $push adds the review document into the feedback array
    events_col.update_one(
        {"_id": ObjectId(event_id)},
        {"$push": {"feedback": review_doc}}
    )
    print("✅ Feedback submitted.")

# --- 5. AGGREGATION (Analytics - Advanced) ---
def generate_stats():
    print("\n--- EVENT ANALYTICS ---")
    pipeline = [
        {"$unwind": "$feedback"}, # Deconstructs the array
        {
            "$group": {
                "_id": "$title",
                "avgRating": {"$avg": "$feedback.rating"},
                "totalReviews": {"$sum": 1}
            }
        }
    ]
    results = events_col.aggregate(pipeline)
    for r in results:
        print(f"Event: {r['_id']} | Avg Rating: {r['avgRating']:.1f} | Reviews: {r['totalReviews']}")

# --- MAIN MENU LOOP ---
def main():
    while True:
        print("\n=== UNI-EVENT MANAGER ===")
        print("1. View Events")
        print("2. Add Event")
        print("3. Register for Event")
        print("4. Leave Feedback")
        print("5. View Stats (Aggregation)")
        print("6. Exit")
        
        choice = input("Select: ")
        
        if choice == '1': view_events()
        elif choice == '2': add_event()
        elif choice == '3': register_student()
        elif choice == '4': leave_feedback()
        elif choice == '5': generate_stats()
        elif choice == '6': break

if __name__ == "__main__":
    main()