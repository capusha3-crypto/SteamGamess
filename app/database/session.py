from sqlalchemy.orm import sessionmaker
from app.database.init_db import engine

LocalSession = sessionmaker(bind=engine)

def get_db():

    db = LocalSession()

    try:
        yield db
    finally:
        db.close()
        