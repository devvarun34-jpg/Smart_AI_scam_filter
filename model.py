import pandas as pd
import torch
from transformers import DistilBertTokenizer, DistilBertModel
from sklearn.linear_model import LogisticRegression
from utils import extract_behavior_features
import numpy as np

from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

# Load model
tokenizer = DistilBertTokenizer.from_pretrained("distilbert-base-uncased")
bert_model = DistilBertModel.from_pretrained("distilbert-base-uncased")

def get_embedding(text):
    inputs = tokenizer(text, return_tensors="pt", truncation=True, padding=True)
    outputs = bert_model(**inputs)
    return outputs.last_hidden_state.mean(dim=1).detach().numpy()

# Train model
def train_model():
    df = pd.read_csv("data.csv")

    X = []
    y = df["label"].values

    for text in df["text"]:
        emb = get_embedding(text)[0]
        behavior = extract_behavior_features(text)
        combined = np.concatenate([emb, behavior])
        X.append(combined)

    X = np.array(X)

    # Use a pipeline with scaling for better performance
    pipeline = Pipeline([
        ('scaler', StandardScaler()),
        ('clf', LogisticRegression(max_iter=1000, class_weight='balanced'))
    ])
    
    pipeline.fit(X, y)

    return pipeline

# Predict
def predict(pipeline, text):
    emb = get_embedding(text)[0]
    behavior = extract_behavior_features(text)
    combined = np.concatenate([emb, behavior])

    score = pipeline.predict_proba([combined])[0][1]
    return score, behavior