from airflow.decorators import dag, task
from datetime import datetime, timedelta
import sys

sys.path.insert(0, '/opt/airflow/scripts')

default_args = {
    'owner': 'fahad',
    'retries': 1,
    'retry_delay': timedelta(minutes=1)
}

@dag(
    dag_id='stock_pipeline',
    description='Daily stock price pipeline for AAPL and GOOGL',
    schedule='0 6 * * *',
    start_date=datetime(2026, 1, 1),
    catchup=False,
    default_args=default_args,
    tags=['stocks', 'pipeline']
)
def stock_pipeline():

    @task
    def process_stock(symbol):
        from extract import fetch_stock_data
        from load import load_stock_data
        records = fetch_stock_data(symbol)
        load_stock_data(records)

    process_stock("AAPL")
    process_stock("GOOGL")

stock_pipeline()