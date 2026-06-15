import psycopg2
import os
from dotenv import load_dotenv

# Load database credentials from .env file
load_dotenv()

def get_db_connection():
    conn = psycopg2.connect(
        host=os.getenv("DB_HOST", "postgres"),
        port=os.getenv("DB_PORT", "5432"),
        dbname=os.getenv("DB_NAME", "stockdb"),
        user=os.getenv("DB_USER", "admin"),
        password=os.getenv("DB_PASSWORD", "admin123")
    )
    return conn

def load_stock_data(records):
    if not records:
        print("No records to load")
        return

    conn = get_db_connection()
    cursor = conn.cursor()

    insert_query = """
        INSERT INTO stock_prices (
            symbol, trade_date, open_price, 
            high_price, low_price, close_price, volume
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        ON CONFLICT (symbol, trade_date) DO NOTHING;
    """

    inserted = 0
    for record in records:
        cursor.execute(insert_query, (
            record["symbol"],
            record["trade_date"],
            record["open_price"],
            record["high_price"],
            record["low_price"],
            record["close_price"],
            record["volume"]
        ))
        if cursor.rowcount == 1:
            inserted += 1

    conn.commit()
    cursor.close()
    conn.close()

    print(f"Inserted {inserted} new records (duplicates skipped automatically)")


# Test it
# Test it
if __name__ == "__main__":
    
    conn = psycopg2.connect(
        host="postgres",
        port="5432",
        dbname="stockdb",
        user="admin",
        password="admin123"
    )
    print("Connected successfully!")
    conn.close()