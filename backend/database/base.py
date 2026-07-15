from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    """
    Base class for all ORM models.
    Every SQLAlchemy model in the project inherits from this class.
    """
    pass