from sqlmodel import SQLModel, Session, create_engine

DATABASE_URL = "sqlite:///rangmanch.db"


engine = create_engine(DATABASE_URL, echo=True)


def create_tables():
    """Creates all the tables in the database based on the models defined in models.py."""

    SQLModel.metadata.create_all(engine)


def get_session():
    """Dependency that provides a database session for interacting with the database."""
    with Session(engine) as session:
        yield session
