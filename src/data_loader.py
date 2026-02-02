import pandas as pd
from sqlalchemy import create_engine
from src.config import CONNECTION_STRING

def load_data_from_db(Query: str) -> pd.DataFrame:
    engine = create_engine(CONNECTION_STRING)
    try:
        df = pd.read_sql(Query, engine)
        print("Data loaded successfully!")
        return df
    except Exception as e:
        print(f"Error: {e}")