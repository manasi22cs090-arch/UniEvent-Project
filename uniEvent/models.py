from datetime import datetime

# Helper to create an Event object
def create_event_document(club_name, title, date_str, location, capacity):
    return {
        "club_name": club_name,
        "title": title,
        "date": datetime.strptime(date_str, "%Y-%m-%d"), # Converts string to Date object
        "location": location,
        "capacity": capacity,
        "registered_students": [], # Array to store student names/IDs
        "feedback": [] # Array to store embedded review documents
    }