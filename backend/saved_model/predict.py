import os
import pickle

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

model = pickle.load(open(os.path.join(BASE_DIR, "model.pkl"), "rb"))
vectorizer = pickle.load(open(os.path.join(BASE_DIR, "vectorizer.pkl"), "rb"))

def predict_url(url):
    X = vectorizer.transform([url])
    result = model.predict(X)[0]

    return "Safe" if result == 1 else "Unsafe"