import pandas as pd
import numpy as np
from datetime import datetime

def load_and_clean_data():
    """
    Simulates loading high-volume raw retail operations data 
    and preparing it for supply chain performance analysis.
    """
    print(f"[{datetime.now().strftime('%H:%M:%S')}] Starting data pipeline initialization...")
    
    # Simulating a dataset of a 10,000+ SKU portfolio across regional warehouses
    np.random.seed(42)
    records = 10500
    
    raw_data = {
        'sku_id': [f"SKU-{i:05d}" for i in range(1, records + 1)],
        'brand_name': np.random.choice(['AlphaRetail', 'OmegaGoods', 'DeltaLogistics', 'SigmaBrands'], records),
        'region': np.random.choice(['North-IN', 'South-IN', 'West-IN', 'East-IN'], records),
        'current_stock_level': np.random.randint(-10, 1500, records), # Intentionally generating negative stock to trigger anomalies
        'daily_burn_rate': np.random.randint(5, 80, records),
        'warehouse_received_days_ago': np.random.randint(1, 15, records),
        'outbound_ship_days_ago': np.random.randint(0, 10, records)
    }
    
    df = pd.DataFrame(raw_data)
    print(f"Loaded {len(df)} simulated operational records successfully.")
    return df

def run_ai_anomaly_detection(df):
    """
    Applies automated heuristic evaluation rules (AI for Data Analysis framework)
    to isolate handling errors, operational bottlenecks, and data gaps.
    """
    print("\nExecuting automated anomaly detection logic...")
    
    # Rule 1: Identify data collection errors (Negative Inventory)
    negative_stock_mask = df['current_stock_level'] < 0
    
    # Rule 2: Identify process bottlenecks (Fulfillment logic delays)
    # If received days is smaller than outbound days, it implies a chronological tracking anomaly
    tracking_anomaly_mask = df['warehouse_received_days_ago'] < df['outbound_ship_days_ago']
    
    # Rule 3: Identify critical stock-out risks
    df['days_of_inventory'] = df['current_stock_level'] / df['daily_burn_rate']
    critical_stock_mask = (df['days_of_inventory'] <= 7) & (df['current_stock_level'] >= 0)
    
    # Tagging anomalies inside the data structure
    df['anomaly_status'] = 'Normal Operations'
    df.loc[negative_stock_mask, 'anomaly_status'] = 'Anomaly: Negative Inventory Balance'
    df.loc[tracking_anomaly_mask, 'anomaly_status'] = 'Bottleneck: Reverse Timeline Entry'
    df.loc[critical_stock_mask, 'anomaly_status'] = 'SOP Alert: Critical Stock-Out Risk'
    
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
    print(f"\n[{datetime.now().strftime('%H:%M:%S')}] Pipeline execution completed. Cleaned data ready for Power BI consumption.")
