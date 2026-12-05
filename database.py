from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

db_url="postgresql+psycopg2://postgres:1234@localhost:5433/fastapicrud"
engine = create_engine(db_url)
sessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)