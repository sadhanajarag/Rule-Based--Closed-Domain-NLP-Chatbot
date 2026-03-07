"""Load all CSV files for the inventory system."""

import pandas as pd
from app.logger import logging

def load_data():
    """
    Load all CSV files.
    
    Returns:
        Tuple of DataFrames: (purchase_df, item_df, stock_df, sourcing_df)
    """
    base_path = r"C:\DS_Material\CSU\NLPChatbot_v1\files_csv"
    
    try:
        # Load all CSV files
        logging.info("Started : Reading the csv files to Dataframe")
        purchase_df = pd.read_csv(f"{base_path}\\purchase_orders.csv", encoding='latin1')
        item_df = pd.read_csv(f"{base_path}\\item.csv", encoding='latin1')
        stock_df = pd.read_csv(f"{base_path}\\stock.csv", encoding='latin1')
        sourcing_df = pd.read_csv(f"{base_path}\\sourcing.csv", encoding='latin1')
        
        print(f"✅ Loaded:")
        print(f"   - Purchase Orders: {len(purchase_df)} records")
        print(f"   - Items: {len(item_df)} records")
        print(f"   - Stock: {len(stock_df)} records")
        print(f"   - Sourcing: {len(sourcing_df)} records")
        logging.info("End : Read the csv files to Dataframe")
        
        return purchase_df, item_df, stock_df, sourcing_df
        
    except FileNotFoundError as e:
        print(f"❌ File not found: {e}")
        return pd.DataFrame(), pd.DataFrame(), pd.DataFrame(), pd.DataFrame()
    except Exception as e:
        print(f"❌ Error loading data: {e}")
        return pd.DataFrame(), pd.DataFrame(), pd.DataFrame(), pd.DataFrame()