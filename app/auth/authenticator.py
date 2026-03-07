"""
Simple authentication - just verify against hardcoded Excel file.
No user creation, just read and validate.
"""

import pandas as pd
import streamlit as st
from app.logger import logging


def load_users_from_excel(excel_path):
    """
    Load users from Excel file.
    
    Args:
        excel_path: Path to Excel file with columns: username, password
        
    Returns:
        Dictionary {username: password}
    """
    try:
        df = pd.read_excel(excel_path)
        
        # Check required columns
        if 'username' not in df.columns or 'password' not in df.columns:
            st.error("❌ Excel must have 'username' and 'password' columns")
            return {}
        
        # Convert to dictionary
        users = {}
        for _, row in df.iterrows():
            username = str(row['username']).strip().lower()
            password = str(row['password']).strip()
            users[username] = password
            logging.info("Get the username and passwword from Excel File")
        
        return users
        
    except FileNotFoundError:
        st.error(f"❌ Excel file not found: {excel_path}")
        st.info("Please create users.xlsx with 'username' and 'password' columns")
        return {}
    
    except Exception as e:
        st.error(f"❌ Error reading Excel: {e}")
        return {}


def authenticate(username, password, users_dict):
    """
    Verify username and password against users dictionary.
    
    Args:
        username: Entered username
        password: Entered password
        users_dict: Dictionary of valid users {username: password}
        
    Returns:
        True if valid, False otherwise
    """
    if not users_dict:
        return False
    
    username = username.strip().lower()
    password = password.strip()
    
    # Check if username exists and password matches
    if username in users_dict and users_dict[username] == password:
        return True
    else:
        return False