from sqlalchemy import create_engine
DATABASE_URL = "postgresql+psycopg2://postgres:Aneesha%401234@localhost:5432/online_retail_db"
engine = create_engine(DATABASE_URL)
