# Simple prediction script
import pandas as pd, joblib, os
model_path = os.environ.get('MODEL_PATH', 'smv_predictor_v1.pkl')
model = joblib.load(model_path)
new_data = pd.read_csv(os.environ.get('NEW_DATA', 'new_data.csv'))
preds = model.predict(new_data[['quantity']])
new_data['prediction'] = preds
new_data.to_csv('predictions.csv', index=False)
print('Saved predictions.csv')
