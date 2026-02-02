from src.data_loader import load_data_from_db
from src.config import QUERY
from src.feature_engineering import build_features

def test_feature_engineering():
    df = load_data_from_db(QUERY)
    feature_engineering = build_features(df)
    assert feature_engineering is not None