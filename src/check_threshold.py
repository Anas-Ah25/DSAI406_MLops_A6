import mlflow
import sys

def check_accuracy(run_id):
    """
    Check if model accuracy is above threshold
    """
    try:
        # Get run from MLflow
        client = mlflow.tracking.MlflowClient()
        run = client.get_run(run_id)

        accuracy = run.data.metrics.get("accuracy", 0)
        print(f"Model accuracy: {accuracy}")
        
        if accuracy >= 0.85:
            print("Model approved for deployment")
            return True
        else:
            print("Model rejected - accuracy below 0.85")
            return False
            
    except Exception as e:
        print(f"Error checking accuracy: {e}")
        return False

if __name__ == "__main__":
    with open("model_info.txt", "r") as f:
        run_id = f.read().strip()
    
    # Check accuracy
    if check_accuracy(run_id):
        sys.exit(0)  # Success
    else:
        sys.exit(1)  # Failure