import pandas as pd
import logging

logging.basicConfig(filename="logs/app.log", level=logging.INFO)

def load_data(path):
    try:
        df = pd.read_csv(path)
        logging.info(f"Loaded data from {path}")
        return df
    except Exception as e:
        logging.error(f"Error loading data: {e}")
        raise

def clean_data(df):
    try:
        # Sample cleaning steps
        df = df.dropna()
        df = df.drop_duplicates()
        logging.info("Data cleaned successfully")
        return df
    except Exception as e:
        logging.error(f"Error cleaning data: {e}")
        raise


