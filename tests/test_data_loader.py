from src.data_loader import load_data_from_db
from src.config import QUERY

def test_load_data():
    df = load_data_from_db(QUERY)
    assert df.shape[0] > 0