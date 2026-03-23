from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.config import settings
from sqlalchemy.orm import declarative_base

Base = declarative_base()


database_url = settings.DATABASE_URL
is_sqlite = "sqlite" in database_url.lower()

engine = create_engine(
    database_url,
    connect_args={"check_same_thread": False} if is_sqlite else {},
    pool_pre_ping=True,
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()