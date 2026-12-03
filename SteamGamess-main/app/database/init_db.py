from sqlalchemy import create_engine
from app.database.base import Base
from app.database.models import User

URL = 'sqlite:///./users.db'

engine = create_engine(url=URL)

Base.metadata.create_all(bind=engine)
