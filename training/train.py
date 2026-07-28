import pandas as pd
from sklearn.linear_model import LinearRegression
import pickle
import os

# Dummy training code
data = pd.DataFrame({'x': [1,2,3], 'y': [2,4,6]})
X = data[['x']]
y = data['y']
model = LinearRegression().fit(X, y)

os.makedirs('models', exist_ok=True)
with open('models/model.pkl', 'wb') as f:
    pickle.dump(model, f)
print("Training completed.")
