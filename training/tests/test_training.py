import os
import pickle

def test_model_file_exists():
    assert os.path.exists("models/model.pkl"), "Model file model.pkl should exist."

def test_model_prediction():
    with open("models/model.pkl", "rb") as f:
        model = pickle.load(f)
    pred = model.predict([[4]])
    assert abs(pred[0] - 8.0) < 1e-4

