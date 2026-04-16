FROM python:3.10-slim

WORKDIR /app

RUN apt-get update && apt-get install -y curl && rm -rf /var/lib/apt/lists/*


COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Accept RUN_ID as build argument
ARG RUN_ID


ENV MODEL_RUN_ID=$RUN_ID

# Script to download model from MLflow (simulated)
RUN echo '#!/bin/bash\n\
echo "Downloading model for Run ID: $MODEL_RUN_ID"\n\
# In a real implementation, you would use the MLflow client to download the model:\n\
# import mlflow\n\
# model = mlflow.sklearn.load_model(f"runs:/{MODEL_RUN_ID}/model")\n\
echo "Model successfully downloaded for Run ID: $MODEL_RUN_ID" > /app/model_downloaded.txt\n\
echo "Model download completed!"\n\
' > download_model.sh && chmod +x download_model.sh

COPY src/ ./src/

RUN ./download_model.sh

# Command to run when container starts
CMD ["python", "src/train.py"]