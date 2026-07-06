import pandas as pd
import numpy as np
from datetime import datetime

def load_and_clean_data():
    """
    Loads raw retail operations data from the repository's data folder
    and prepares it for supply chain performance analysis.
    """
    print(f"[{datetime.now().strftime('%H:%M:%S')}] Starting data pipeline initialization...")
    
    # POINTING DIRECTLY TO YOUR REPOSITORY FILE PATH
    file_path = "data/simulated_sku_inventory.csv"
    
    try:
        # Reading the CSV data text and turning it into a Pandas DataFrame
        df = pd.read_csv(file_path)
        print(f"Loaded {len(df)} operational records successfully from {file_path}.")
        return df
    except FileNotFoundError:
        print(f"🚨 CRITICAL ERROR: The file could not be found at '{file_path}'. Check your folders!")
        return None

def run_ai_anomaly_detection(df):
    """
    Applies automated heuristic evaluation rules (AI for Data Analysis framework)
    to isolate handling errors, operational bottlenecks, and data gaps.
    """
    if df is None:
        print("Pipeline aborted: No data available to analyze.")
        return None
        
    print("\nExecuting automated anomaly detection logic...")
    
    # Rule 1: Identify data collection errors (Negative Inventory)
    negative_stock_mask = df['current_stock_level'] < 0
    
    # Rule 2: Identify process bottlenecks (Fulfillment logic delays / Reverse timelines)
    tracking_anomaly_mask = df['warehouse_received_days_ago'] < df['outbound_ship_days_ago']
    
    # Rule 3: Identify critical stock-out risks safely (Handling Divide-by-Zero)
    df['days_of_inventory'] = np.where(df['daily_burn_rate'] > 0, df['current_stock_level'] / df['daily_burn_rate'], 999)
    critical_stock_mask = (df['days_of_inventory'] <= 7) & (df['current_stock_level'] >= 0)
    
    # Tagging anomalies inside the data structure (Short-Circuit Logic via Assignment Order)
    df['anomaly_status'] = 'Normal Operations'
    df.loc[critical_stock_mask, 'anomaly_status'] = 'SOP Alert: Critical Stock-Out Risk'
    df.loc[tracking_anomaly_mask, 'anomaly_status'] = 'Bottleneck: Reverse Timeline Entry'
    df.loc[negative_stock_mask, 'anomaly_status'] = 'Anomaly: Negative Inventory Balance'
    
    # Generate summary metrics for reporting
    summary = df['anomaly_status'].value_counts()
    print("\n--- OPERATIONAL ANOMALY DETECTION REPORT ---")
    for status, count in summary.items():
        print(f" * {status}: {count} SKUs flagged")
        
    return df

if __name__ == "__main__":
    # Execute the end-to-end data validation process
    raw_inventory_df = load_and_clean_data()
    processed_inventory_df = run_ai_anomaly_detection(raw_inventory_df)
    
    if processed_inventory_df is not None:
        print(f"\n[{datetime.now().strftime('%H:%M:%S')}] Pipeline execution completed. Cleaned data ready for Power BI consumption.")
