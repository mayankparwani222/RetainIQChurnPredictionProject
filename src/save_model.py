from src.train import train_model
import joblib 

def save_model():
    model, pipeline = train_model()
    # Save model
    joblib.dump(model, "model/churn_model.pkl")
    print("Model saved as ",'churn_model.pkl')
    joblib.dump(pipeline, "model/pipeline.pkl")
    print("Model saved as ",'pipeline.pkl')

if __name__ == "__main__":
    save_model()