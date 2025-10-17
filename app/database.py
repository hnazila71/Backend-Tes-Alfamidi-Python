from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Ganti dengan connection string Anda
SQLALCHEMY_DATABASE_URL = "postgresql://neondb_owner:npg_w2Hufya6BKYn@ep-proud-shape-adruoedc-pooler.c-2.us-east-1.aws.neon.tech/inventory_python?sslmode=require&channel_binding=require"

engine = create_engine(SQLALCHEMY_DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

# Dependency untuk menyediakan sesi database per request
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()