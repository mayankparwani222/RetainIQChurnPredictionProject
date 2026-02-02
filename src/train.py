from src.config import QUERY, TRAIN_FEATURES,TEST_SIZE, RANDOM_STATE
from src.data_loader import load_data_from_db
from src.feature_engineering import build_features
from sklearn.model_selection import train_test_split
from src.model import get_model
from src.preprocessor import get_preprocessor

def train_model():
    # Load Data
    df = load_data_from_db(QUERY)
    # Apply Feature Engineering
    df = build_features(df)
    # Target label
    df['churn'] = (
        (df['days_since_last_login'] > 30) &
        ((df['payment_delay_flag'] == 1) | (df['low_usage_flag'] == 1))
    ).astype(int)
    
    x = df[TRAIN_FEATURES]
    y = df["churn"]
    
    # Split
    x_train, x_test, y_train, y_test = train_test_split(
        x, y, test_size=TEST_SIZE, random_state=RANDOM_STATE
    )

    pipeline = get_preprocessor()
    
    pipeline.fit(x_train, y_train)
    
    model = get_model(x_train,y_train,x_test,y_test)

    return model, pipeline


if __name__ == "__main__":
    model, _ = train_model()
    print("✅ Model training completed successfully")