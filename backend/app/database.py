from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from .config import settings

engine = create_engine(        #Соединение с бд
    settings.database_url,
    connect_args={"check_same_thread": False},
)

SesionLocal = sessionmaker(autocommit=False, autoflush=False,bind=engine)
Base = declarative_base()

def get_db():
    db = SesionLocal()
    try:
        yield db
    finally:
        db.close()

def init_db(): #Инициализирует базу данных
    Base.metadata.create_all(bind=engine)