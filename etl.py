# Simple ETL: download CSVs from S3 and insert into Postgres
import os, io, logging
import boto3, pandas as pd
from sqlalchemy import create_engine, MetaData, Table, Column, Integer, String, Float, DateTime
from datetime import datetime

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

S3_BUCKET = os.environ.get('S3_BUCKET', 'smv-data-bucket')
S3_PREFIX = os.environ.get('S3_PREFIX', '')
PG_HOST = os.environ.get('POSTGRES_HOST', 'smv-postgres.c18qo6wkyztn.eu-north-1.rds.amazonaws.com')
PG_DB = os.environ.get('POSTGRES_DB', 'smv_db')
PG_USER = os.environ.get('POSTGRES_USER', 'smv_user')
PG_PASS = os.environ.get('POSTGRES_PASSWORD', 'smv_pass123')
PG_PORT = os.environ.get('POSTGRES_PORT', '5432')

s3 = boto3.client('s3', region_name=os.environ.get('AWS_REGION', 'eu-north-1'))

engine = create_engine(f'postgresql://{PG_USER}:{PG_PASS}@{PG_HOST}:{PG_PORT}/{PG_DB}', pool_pre_ping=True)
metadata = MetaData()

processed = Table('processed_data', metadata,
                  Column('orderid', Integer),
                  Column('customer', String(200)),
                  Column('product', String(200)),
                  Column('quantity', Integer),
                  Column('price', Float),
                  Column('date', String(50)),
                  Column('ingested_at', DateTime))

metadata.create_all(engine)

def process_csv_object(key):
    logging.info(f'Processing s3://{S3_BUCKET}/{key}')
    obj = s3.get_object(Bucket=S3_BUCKET, Key=key)
    df = pd.read_csv(io.BytesIO(obj['Body'].read()))
    # Keep expected columns if present
    expected = ['OrderID','Customer','Product','Quantity','Price','Date']
    cols = [c for c in expected if c in df.columns]
    df = df[cols].copy()
    df['ingested_at'] = datetime.utcnow()
    df.columns = [c.lower() for c in df.columns]
    df.to_sql('processed_data', engine, if_exists='append', index=False)
    logging.info(f'Loaded {len(df)} rows from {key}')

def main():
    resp = s3.list_objects_v2(Bucket=S3_BUCKET, Prefix=S3_PREFIX)
    for obj in resp.get('Contents', []):
        if obj['Key'].endswith('.csv'):
            process_csv_object(obj['Key'])

if __name__ == '__main__':
    main()
