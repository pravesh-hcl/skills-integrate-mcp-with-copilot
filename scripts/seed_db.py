"""Small seed script to populate the DB with initial activities for development."""
from src.models import get_session, Activity, Participant

DEFAULT_ACTIVITIES = [
    {
        "name": "Chess Club",
        "description": "Learn strategies and compete in chess tournaments",
        "schedule": "Fridays, 3:30 PM - 5:00 PM",
        "max_participants": 12,
        "participants": ["michael@mergington.edu", "daniel@mergington.edu"],
    },
    {
        "name": "Programming Class",
        "description": "Learn programming fundamentals and build software projects",
        "schedule": "Tuesdays and Thursdays, 3:30 PM - 4:30 PM",
        "max_participants": 20,
        "participants": ["emma@mergington.edu", "sophia@mergington.edu"],
    },
    {
        "name": "Gym Class",
        "description": "Physical education and sports activities",
        "schedule": "Mondays, Wednesdays, Fridays, 2:00 PM - 3:00 PM",
        "max_participants": 30,
        "participants": ["john@mergington.edu", "olivia@mergington.edu"],
    },
]


def seed():
    with get_session() as session:
        existing = session.exec("SELECT COUNT(*) FROM activity").all()
        # crude check: if activities exist, skip
        if existing and existing[0] and existing[0] > 0:
            print("DB already seeded; skipping.")
            return

        for act in DEFAULT_ACTIVITIES:
            activity = Activity(
                name=act["name"],
                description=act.get("description"),
                schedule=act.get("schedule"),
                max_participants=act.get("max_participants", 0),
            )
            session.add(activity)
            session.commit()
            for email in act.get("participants", []):
                participant = Participant(email=email, activity_id=activity.id)
                session.add(participant)
            session.commit()

        print("Seeded DB with default activities.")


if __name__ == "__main__":
    seed()
