from backend.database.database import create_database

# Import models so SQLAlchemy registers them
import backend.database.models

if __name__ == "__main__":
    create_database()
    print("Database initialized successfully.")