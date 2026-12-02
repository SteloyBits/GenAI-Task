# Reference / checkpoint file — NOT a starter file to copy-paste from.
#
# This is what database.py should look like at the END of this topic's
# demo, after typing it live as instructed. Replace "yourpassword" with
# your actual MySQL root password.

import os
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
from dotenv import load_dotenv

load_dotenv()

db_name = os.getenv("DB_NAME")
db_user = os.getenv("DB_USER")
db_password = os.getenv("DB_PASSWORD")

DATABASE_URL = f"mysql+pymysql://{db_user}:{db_password}@localhost:3306/{db_name}"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()
