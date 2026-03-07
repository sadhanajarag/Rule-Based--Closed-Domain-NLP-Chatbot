"""
Inventory Assistance System - Simple Excel Authentication
Verifies login against hardcoded users.xlsx file
"""

import streamlit as st
from app.logic.states import ChatState
from app.data.loader import load_data
from app.data import queries
from app.logger import logging
from app.auth.authenticator import load_users_from_excel, authenticate

# Import flow modules
from app.flows import flow_supplier, flow_purchase, flow_item, flow_stock


# ============================================================================
# SETUP
# ============================================================================
st.set_page_config(
    page_title="Inventory Assistance System", 
    page_icon="📦", 
    layout="wide"
)

# Load users from Excel (once)
if "users" not in st.session_state:
    # Path to your Excel file with username and password columns
    excel_path = r"C:\DS_Material\CSU\NLPChatbot_v1\users.xlsx"  # Change this to your Excel file path
    st.session_state.users = load_users_from_excel(excel_path)

# Initialize state (start with LOGIN)
if "state" not in st.session_state:
    st.session_state.authenticated = False
    st.session_state.username = None
    st.session_state.state = ChatState.LOGIN
    logging.info ("Login State Initiated")

# ============================================================================
# LOGIN SCREEN
# ============================================================================
if st.session_state.state == ChatState.LOGIN:
    st.title("🔐 Inventory System - Login")
    st.info("Please login with your credentials")
    
    # Check if users loaded
    if not st.session_state.users:
        st.error("⚠️ No users loaded from Excel file!")
        st.stop()
    
    # Login form
    with st.form("login_form"):
        username = st.text_input("Username", placeholder="Enter username")
        password = st.text_input("Password", type="password", placeholder="Enter password")
        submit = st.form_submit_button("🔑 Login", use_container_width=True)
        
        if submit:
            if not username or not password:
                st.error("❌ Please enter both username and password")
            else:
                # Verify credentials
                if authenticate(username, password, st.session_state.users):
                    st.session_state.authenticated = True
                    st.session_state.username = username
                    st.session_state.state = ChatState.MAIN_MENU
                    st.success(f"✅ Welcome, {username}!")
                    st.rerun()
                else:
                    st.error("❌ Invalid username or password")
    
# ============================================================================
# REDIRECT IF NOT AUTHENTICATED
# ============================================================================
elif not st.session_state.authenticated:
    st.error("❌ Not authenticated! Please login.")
    if st.button("Go to Login"):
        st.session_state.state = ChatState.LOGIN
        st.rerun()


# ============================================================================
# AUTHENTICATED - LOAD DATA & SHOW APP
# ============================================================================
elif st.session_state.authenticated:
    
    # Load data once (cached)
    if "data" not in st.session_state:
        with st.spinner("📥 Loading data..."):
            st.session_state.data = load_data()
            purchase_df, item_df, stock_df, sourcing_df = st.session_state.data
            
            # Build spaCy vocabulary
            if not item_df.empty:
                with st.spinner("Building vocabulary..."):
                    vocab = queries.build_vocabulary(item_df)
                    st.session_state.vocabulary = vocab
    
    # Unpack data
    purchase_df, item_df, stock_df, sourcing_df = st.session_state.data
    
    # Header with logout
    col1, col2 = st.columns([4, 1])
    with col1:
        st.title("📦 Inventory Assistance System Chatbot")
        if "vocabulary" in st.session_state and st.session_state.vocabulary:
            st.caption("🧠 Always ready to help!!")
    with col2:
        st.write("")
        if st.button("🚪 Logout"):
            st.session_state.authenticated = False
            st.session_state.username = None
            st.session_state.state = ChatState.LOGIN
            st.rerun()
    
    st.caption(f"👤 Logged in as: **{st.session_state.username}**")
    st.markdown("---")
    
    
    # ========================================================================
    # MAIN MENU
    # ========================================================================
    if st.session_state.state == ChatState.MAIN_MENU:
        st.subheader("What would you like to search?")
        
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("🏭 Supplier Part Information", use_container_width=True):
                st.session_state.state = ChatState.SUPPLIER_SEARCH_METHOD
                st.rerun()
            
            if st.button("📋 Purchase Order Information", use_container_width=True):
                st.session_state.state = ChatState.PO_SEARCH_METHOD
                st.rerun()
        
        with col2:
            if st.button("📄 Item Information", use_container_width=True):
                st.session_state.state = ChatState.ITEM_SEARCH_METHOD
                st.rerun()
            
            if st.button("📦 Stock Information", use_container_width=True):
                st.session_state.state = ChatState.STOCK_SEARCH_METHOD
                st.rerun()
        
        st.markdown("---")
        if st.button("❌ Exit", use_container_width=True):
            st.session_state.state = ChatState.EXIT
            st.rerun()
    
    
    # ========================================================================
    # FLOW 1: SUPPLIER
    # ========================================================================
    elif st.session_state.state == ChatState.SUPPLIER_SEARCH_METHOD:
        logging.info("Method supplier_search_method initiated")
        flow_supplier.supplier_search_method()
    
    elif st.session_state.state == ChatState.SEARCH_BY_SITE:
        logging.info("Method search_by_supplier_site initiated")
        flow_supplier.search_by_supplier_site(purchase_df)
    
    elif st.session_state.state == ChatState.SEARCH_BY_PART:
        logging.info("Method search_by_part_number initiated")
        flow_supplier.search_by_part_number(purchase_df)
    
    
    # ========================================================================
    # FLOW 2: PURCHASE ORDER
    # ========================================================================
    elif st.session_state.state == ChatState.PO_SEARCH_METHOD:
        logging.info("Method search_by_requisition initiated")
        flow_purchase.po_search_method()
    
    elif st.session_state.state == ChatState.SEARCH_BY_PO:
        logging.info("Method search_by_requisition initiated")
        flow_purchase.search_by_po(purchase_df)
    
    elif st.session_state.state == ChatState.SEARCH_BY_REQUISITION:
        logging.info("Method search_by_requisition initiated")
        flow_purchase.search_by_requisition(purchase_df)
    
    
    # ========================================================================
    # FLOW 3: ITEM (spaCy)
    # ========================================================================
    elif st.session_state.state == ChatState.ITEM_SEARCH_METHOD:
        logging.info("Method item_search_method initiated")
        flow_item.item_search_method()
    
    elif st.session_state.state == ChatState.SEARCH_BY_ITEM_NUMBER:
        logging.info("Method search_by_item_number initiated")
        flow_item.search_by_item_number(item_df)
    
    elif st.session_state.state == ChatState.SEARCH_BY_CATEGORY:
        logging.info("Method search_by_category initiated")
        flow_item.search_by_category(item_df)
    
    elif st.session_state.state == ChatState.SEARCH_BY_DESCRIPTION:
        logging.info("Method search_by_description initiated")
        flow_item.search_by_description(item_df)
    
    
    # ========================================================================
    # FLOW 4: STOCK (spaCy)
    # ========================================================================
    elif st.session_state.state == ChatState.STOCK_SEARCH_METHOD:
        logging.info("Method stock_search_method initiated")
        flow_stock.stock_search_method()
    
    elif st.session_state.state == ChatState.SEARCH_STOCK_BY_ITEM:
        logging.info("Method search_stock_by_item initiated")
        flow_stock.search_stock_by_item(stock_df)
    
    elif st.session_state.state == ChatState.SEARCH_STOCK_BY_DESC:
        logging.info("Method search_stock_by_description initiated")
        flow_stock.search_stock_by_description(stock_df)
    
    elif st.session_state.state == ChatState.SEARCH_STOCK_BY_LOCATION:
        logging.info("Method search_stock_by_location initiated")
        flow_stock.search_stock_by_location(stock_df)
    
    
    # ========================================================================
    # EXIT
    # ========================================================================
    elif st.session_state.state == ChatState.EXIT:
        st.success("✅ Thank you!")
        st.balloons()
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button("🔄 Restart", use_container_width=True):
                st.session_state.state = ChatState.MAIN_MENU
                st.rerun()
        with col2:
            if st.button("🚪 Logout", use_container_width=True):
                st.session_state.authenticated = False
                st.session_state.state = ChatState.LOGIN
                st.rerun()