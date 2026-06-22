from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# PostgreSQL connection string (user: postgres, password: postgres, db: postgres, port: 5435)
SQLALCHEMY_DATABASE_URL = "postgresql://postgres:postgres@127.0.0.1:5435/postgres"

engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Функція для отримання сесії бази даних
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()