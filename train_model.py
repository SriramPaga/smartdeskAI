import pandas as pd
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import os

print("🔹 Starting AI model training...")

# -----------------------------
# Paths
# -----------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATASET_PATH = os.path.join(BASE_DIR, "dataset.csv")
MODEL_SAVE_PATH = os.path.join(BASE_DIR, "model.pkl")
VECTORIZER_SAVE_PATH = os.path.join(BASE_DIR, "vectorizer.pkl")

# -----------------------------
# Load Dataset
# -----------------------------
print("📂 Loading dataset...")

df = pd.read_csv(DATASET_PATH)

print("Dataset loaded successfully")
print("Total samples:", len(df))

# -----------------------------
# Prepare Data
# -----------------------------
X = df["text"]        # input
y = df["category"]    # label (ONLY category for ML)

# -----------------------------
# Vectorization (NLP)
# -----------------------------
print("🧠 Vectorizing text...")

vectorizer = TfidfVectorizer()
X_vec = vectorizer.fit_transform(X)

# -----------------------------
# Train Model
# -----------------------------
print("🤖 Training ML model...")

model = LogisticRegression(max_iter=1000)
model.fit(X_vec, y)

print("Model training complete")

# -----------------------------
# Save Model
# -----------------------------
print("💾 Saving model files...")

joblib.dump(model, MODEL_SAVE_PATH)
joblib.dump(vectorizer, VECTORIZER_SAVE_PATH)

print("✅ Model saved as model.pkl")
print("✅ Vectorizer saved as vectorizer.pkl")

print("🎉 Training pipeline completed successfully!")
