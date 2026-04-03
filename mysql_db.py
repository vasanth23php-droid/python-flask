from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# Create database engine
engine = create_engine("mysql+pymysql://user:password@localhost/database_name")

# Base class for models
Base = declarative_base()

# Create session factory
SessionLocal = sessionmaker(bind=engine)

# Create session
session = SessionLocal()
