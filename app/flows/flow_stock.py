"""Stock Information Flow (with spaCy Description Search)"""

import streamlit as st
from app.logic.states import ChatState
from app.data import queries
from app.utils.helpers import get_locations


def stock_search_method():
    """Display stock search method selection."""
    st.subheader("Stock - Search Method")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("🔢 By Item Number", use_container_width=True):
            st.session_state.state = ChatState.SEARCH_STOCK_BY_ITEM
            st.rerun()
    
    with col2:
        if st.button("📝 By Description", use_container_width=True):
            st.session_state.state = ChatState.SEARCH_STOCK_BY_DESC
            st.rerun()
    
    with col3:
        if st.button("📍 By Location", use_container_width=True):
            st.session_state.state = ChatState.SEARCH_STOCK_BY_LOCATION
            st.rerun()
    
    if st.button("⬅️ Back to Main Menu"):
        st.session_state.state = ChatState.MAIN_MENU
        st.rerun()


def search_stock_by_item(stock_df):
    """Search stock by item number."""
    st.subheader("Search Stock by Item Number")
    
    item_number = st.text_input("Enter Item Number", help="Enter the item number")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("🔍 Search", use_container_width=True):
            if not item_number:
                st.error("❌ Please enter an item number")
            else:
                result = queries.search_stock_by_item(stock_df, item_number)
                
                st.markdown("---")
                st.subheader("Search Results")
                
                if result.empty:
                    st.warning("No stock found")
                    
                    # Fuzzy suggestions
                    suggestions = queries.get_fuzzy_matches(stock_df, "ITEM_NUMBER", item_number)
                    if suggestions:
                        st.info("💡 Did you mean:")
                        for match, score in suggestions:
                            st.write(f"- **{match}** ({score}% similar)")
                else:
                    st.success(f"✅ Found {len(result)} stock record(s)")
                    st.dataframe(result, use_container_width=True)
    
    with col2:
        if st.button("⬅️ Back", use_container_width=True):
            st.session_state.state = ChatState.STOCK_SEARCH_METHOD
            st.rerun()


def search_stock_by_description(stock_df):
    """Search stock by description (spaCy NLP)."""
    st.subheader("Search Stock by Description")
        
    description = st.text_input(
        "Enter Description", 
        help="E.g., 'bearing' or 'belt' - spaCy understands context!"
    )
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("🔍 Search", use_container_width=True):
            if not description:
                st.error("❌ Please enter a description")
            else:
                # Uses spaCy NLP vocabulary search!
                result = queries.search_stock_by_description(stock_df, description)
                
                st.markdown("---")
                st.subheader("Search Results")
                
                if result.empty:
                    st.warning("No stock found with matching description")
                    st.info("💡 Try broader terms like 'bearing' or 'fuse'")
                else:
                    st.success(f"✅ Found {len(result)} stock record(s) using NLP matching")
                    st.dataframe(result, use_container_width=True)
    
    with col2:
        if st.button("⬅️ Back", use_container_width=True):
            st.session_state.state = ChatState.STOCK_SEARCH_METHOD
            st.rerun()


def search_stock_by_location(stock_df):
    """Search stock by location (dropdown)."""
    st.subheader("Search Stock by Location")
    
    locations = get_locations(stock_df)
    
    if not locations:
        st.error("⚠️ No locations found in data")
    else:
        location = st.selectbox("Select Location", ["-- Select --"] + locations)
        st.caption(f"ℹ️ {len(locations)} location(s) available")
        
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("🔍 Search", use_container_width=True):
                if location == "-- Select --":
                    st.error("❌ Please select a location")
                else:
                    result = queries.search_stock_by_location(stock_df, location)
                    
                    st.markdown("---")
                    st.subheader("Search Results")
                    
                    if result.empty:
                        st.warning("No stock found at this location")
                    else:
                        st.success(f"✅ Found {len(result)} stock record(s)")
                        st.dataframe(result, use_container_width=True)
        
        with col2:
            if st.button("⬅️ Back", use_container_width=True):
                st.session_state.state = ChatState.STOCK_SEARCH_METHOD
                st.rerun()