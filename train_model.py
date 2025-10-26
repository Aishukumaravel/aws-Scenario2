# Train a simple model from Postgres and save to disk
import pandas as pd
from sqlalchemy import create_engine
from sklearn.linear_model import LinearRegression
import joblib
import os

PG_HOST = os.environ.get('POSTGRES_HOST', 'smv-postgres.c18qo6wkyztn.eu-north-1.rds.amazonaws.com')
PG_DB = os.environ.get('POSTGRES_DB', 'smv_db')
PG_USER = os.environ.get('POSTGRES_USER', 'smv_user')
PG_PASS = os.environ.get('POSTGRES_PASSWORD', 'smv_pass123')
PG_PORT = os.environ.get('POSTGRES_PORT', '5432')

engine = create_engine(f'postgresql://{PG_USER}:{PG_PASS}@{PG_HOST}:{PG_PORT}/{PG_DB}')
df = pd.read_sql('SELECT quantity, price FROM processed_data WHERE quantity IS NOT NULL AND price IS NOT NULL', engine)

if df.empty:
    print('No data available in processed_data. Run ETL first.')
else:
    X = df[['quantity']]
    y = df['price']
    model = LinearRegression()
    model.fit(X, y)
    joblib.dump(model, 'smv_predictor_v1.pkl')
    print('Saved smv_predictor_v1.pkl')
