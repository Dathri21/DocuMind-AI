
from app.database.connection import engine, Base

from app.database.models import (
    User,
    Document,
    Conversation,
    ChatMessage
)


def initialize_database():
    Base.metadata.create_all(bind=engine)
    print("DocuMind AI database tables created successfully!")


if __name__ == "__main__":
    initialize_database()
