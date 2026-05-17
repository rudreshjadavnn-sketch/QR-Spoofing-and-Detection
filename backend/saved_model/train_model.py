import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import pickle
import os

# 🔥 STEP 1: Load dataset
df = pd.read_csv("dataset.csv")   # change name if needed

# 🔥 STEP 2: Check columns
print("Columns:", df.columns)

# Usually columns are: url, type
# Rename if needed
df = df.rename(columns={"type": "label"})

# 🔥 STEP 3: Convert labels
# benign = safe (1), others = unsafe (0)
df["label"] = df["label"].apply(lambda x: 1 if x == "benign" else 0)

# 🔥 STEP 4: Clean data
df = df[["url", "label"]]
df = df.dropna()

# 🔥 STEP 5: Features (IMPORTANT)
vectorizer = TfidfVectorizer(
    analyzer='char',
    ngram_range=(2, 5),
    max_features=5000
)

X = vectorizer.fit_transform(df["url"])
y = df["label"]

# 🔥 STEP 6: Train/Test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 🔥 STEP 7: Train model
model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)

# 🔥 STEP 8: Evaluate
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print("✅ Accuracy:", accuracy)

# 🔥 STEP 9: Save model
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

pickle.dump(model, open(os.path.join(BASE_DIR, "model.pkl"), "wb"))
pickle.dump(vectorizer, open(os.path.join(BASE_DIR, "vectorizer.pkl"), "wb"))

print("✅ Model trained and saved successfully!")