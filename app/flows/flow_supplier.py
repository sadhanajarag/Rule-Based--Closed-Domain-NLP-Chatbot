"""Supplier Part Information Flow"""

import streamlit as st
from app.logic.states import ChatState
from app.data import queries
from app.utils.helpers import get_suppliers, get_sites


def supplier_search_method():
    """Display supplier search method selection."""
    st.subheader("Supplier Part - Search Method")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("🏢 By Supplier & Site", use_container_width=True):
            st.session_state.state = ChatState.SEARCH_BY_SITE
            st.rerun()
    
    with col2:
        if st.button("🔢 By Part Number", use_container_width=True):
            st.session_state.state = ChatState.SEARCH_BY_PART
            st.rerun()
    
    if st.button("⬅️ Back to Main Menu"):
        st.session_state.state = ChatState.MAIN_MENU
        st.rerun()


def search_by_supplier_site(purchase_df):
    """Search by supplier and site (dropdown)."""
    st.subheader("Search by Supplier & Site")
    
    if purchase_df.empty:
        st.error("⚠️ No data loaded!")
        if st.button("⬅️ Back"):
            st.session_state.state = ChatState.SUPPLIER_SEARCH_METHOD
            st.rerun()
        return
    
    # Get suppliers
    suppliers = get_suppliers(purchase_df)
    
    if not suppliers:
        st.error("⚠️ No suppliers found")
    else:
        # Supplier dropdown
        supplier = st.selectbox("Select Supplier", ["-- Select --"] + suppliers)
        
        # Site dropdown (filtered by supplier)
        if supplier != "-- Select --":
            sites = get_sites(purchase_df, supplier)
            
            if sites:
                site = st.selectbox("Select Site", ["-- Select --"] + sites)
                st.caption(f"ℹ️ {len(sites)} site(s) available for this supplier")
            else:
                site = None
                st.warning(f"⚠️ No sites found for {supplier}")
        else:
            site = None
            st.info("👆 Please select a supplier first")
        
        st.markdown("---")
        
        # Search button
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("🔍 Search", use_container_width=True):
                if supplier == "-- Select --":
                    st.error("❌ Please select a supplier")
                elif site is None or site == "-- Select --":
                    st.error("❌ Please select a site")
                else:
                    result = queries.search_by_supplier_and_site(purchase_df, supplier, site)
                    
                    st.markdown("---")
                    st.subheader("Search Results")
                    
                    if result.empty:
                        st.warning("No records found")
                    else:
                        st.success(f"✅ Found {len(result)} record(s)")
                        st.dataframe(result, use_container_width=True)
        
        with col2:
            if st.button("⬅️ Back", use_container_width=True):
                st.session_state.state = ChatState.SUPPLIER_SEARCH_METHOD
                st.rerun()


def search_by_part_number(purchase_df):
    """Search by part number (text input)."""
    st.subheader("Search by Part Number")
    
    part_number = st.text_input("Enter Part Number", help="Enter the supplier part number")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("🔍 Search", use_container_width=True):
            if not part_number:
                st.error("❌ Please enter a part number")
            else:
                result = queries.search_by_part_number(purchase_df, part_number)
                
                st.markdown("---")
                st.subheader("Search Results")
                
                if result.empty:
                    st.warning("No exact match found")
                    
                    # Fuzzy suggestions
                    suggestions = queries.get_fuzzy_matches(purchase_df, "ITEM_NUMBER", part_number)
                    if suggestions:
                        st.info("💡 Did you mean one of these?")
                        for match, score in suggestions:
                            st.write(f"- **{match}** ({score}% similar)")
                    else:
                        st.info("ℹ️ No similar part numbers found")
                else:
                    st.success(f"✅ Found {len(result)} record(s)")
                    st.dataframe(result, use_container_width=True)
    
    with col2:
        if st.button("⬅️ Back", use_container_width=True):
            st.session_state.state = ChatState.SUPPLIER_SEARCH_METHOD
            st.rerun()