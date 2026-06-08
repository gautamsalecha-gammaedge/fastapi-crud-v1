from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import sessionmaker

# DATABASE_URL = "postgresql://myuser:mypassword@localhost/itemsdb"
# DATABASE_URL = "postgresql+psycopg://postgres:newpassword123@localhost:5432/fastapi_bb"
DATABASE_URL = "postgresql+psycopg://postgres:newpassword123@host.docker.internal:5432/fastapi_bb"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()