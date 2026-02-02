from src.save_model import save_model
from src.config import FOLDER_PATH
from pathlib import Path

def test_save_model():
    save_model()
    churn_model = Path(FOLDER_PATH) / 'model/churn_model.pkl'
    pipeline = Path(FOLDER_PATH) / 'model/pipeline.pkl'
    path1_flag = churn_model.exists() and churn_model.is_file()
    path2_flag = pipeline.exists() and pipeline.is_file()
    assert path1_flag and path2_flag