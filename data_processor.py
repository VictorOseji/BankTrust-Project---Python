import pandas as pd
import numpy as np
import logging
from datetime import datetime
import os


#################################################################################
### Function to fetch dataset
#################################################################################

def fetch_data(csv_file_path):
    """Fetch dt from CSV File"""
    try:
        # Check if file exists
        if not os.path.exists(csv_file_paths):
            print(f"CSV file not found: {csv_file_path}")
            return None

        # Read CSV file
        data = pd.read_csv(csv_file_path)
        print(f"Successfully loaded {len(data)} transaction from {csv_file_path}.")
        return data

    except Exception as e:
        print(f"Error loading data from CSV: {str(e)}")
        return None


#################################################################################
### Function to Preprocess Data
#################################################################################

def preprocess_data(data):
    """ Precrocessing the trasaction dataset with consistency checks."""
    if data is None:
        logging.error("No data available. Please fetch data first")
        return None

    print("Starting Data Preprocessing...")
    df = data.copy()

    total_duplicates = df.duplicated().sum()
    transaction_duplicates = df['TransactionID'].duplicated().sum()
    print(f"The total duplicates is {total_duplicates}")
    print(f"The total transaction duplicates is: {transaction_duplicates}")

    df = df.drop_duplicates(subset = ['TransactionID'])
    unique_customers = df['CustomerID'].nunique()
    print(f"Unique customers: {unique_customers}")

    df['CustomerDOB'] = pd.to_datetime(df['CustomerDOB'], errors = 'coerce')

    # Handle missing values
    df = df.dropna()

    # Ensure proper datetime format
    df['TransactionDate'] = pd.to_datetime(df['TransactoinDate'], errors = 'coerce')
    return df


#################################################################################
### Function to calculate RFM Metrics
#################################################################################

def calculate_rfm_metrics(data):
    """Calculate RFM Metrics"""
    if date is None:
        print("No data available. Please fetch and preprocess data first.")
        return None

    logging.info("Calculating RFM Metrics...")

    reference_date = data['TransactionDate'].max() + pd.Timedelta (days = 1)

    rfm_df = data.groupby('CUstomerID').agg({
        'TransactionDate': lambda x: (reference_date - x.max()).days,
        'TransactionID': 'count',
        'TransactionAmount': 'sum'
    }).reset_index()

    rfm_df.columns = ["CustomerID","Recency","Frequency","Monetary"]

    # Add customer demographics
    customer_demographics = data.groupby('CustomerID').agg({
        'CustomerDOB': 'first',
        'CustGender': 'first',
        'CustLocation': 'first',
        'CustAccountBalance': 'last'
    }).reset_index()

    rfm_df = rfm_df.merge(customer_demographics, on = 'CustomerID', how = 'left')

    return rfm_df