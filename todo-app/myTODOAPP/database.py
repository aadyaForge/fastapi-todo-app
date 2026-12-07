import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Read the database URL from the environment. Falls back to a local SQLite file
# so the app runs with zero setup. On Render/Railway set DATABASE_URL to Postgres.
SQLALCHEMY_DB_URL = os.getenv("DATABASE_URL", "sqlite:///./todosapp.db")

# Some hosts give "postgres://", SQLAlchemy needs "postgresql://"
if SQLALCHEMY_DB_URL.startswith("postgres://"):
    SQLALCHEMY_DB_URL = SQLALCHEMY_DB_URL.replace("postgres://", "postgresql://", 1)

connect_args = {"check_same_thread": False} if SQLALCHEMY_DB_URL.startswith("sqlite") else {}
engine = create_engine(SQLALCHEMY_DB_URL, connect_args=connect_args)
sessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def get_db():
    db = sessionLocal()
    try:
        yield db
    finally:
        db.close()
