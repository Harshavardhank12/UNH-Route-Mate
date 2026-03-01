from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Connect to local MySQL database
DATABASE_URL = "mysql+pymysql://root:yourpassword@localhost:3306/routemate"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()


def init_db():
    """Create all tables in the database."""
    Base.metadata.create_all(bind=engine)