from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

from dotenv import load_dotenv
import os

load_dotenv()

SQL_ALCHEMY_URL = os.environ.get("SQL_ALCHEMY_URL")
engine = create_engine(SQL_ALCHEMY_URL, connect_args={"check_same_thread": False})
sessionlocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


Base = declarative_base()