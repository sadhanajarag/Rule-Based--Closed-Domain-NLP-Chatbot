"""Item Information Flow (with spaCy Description Search)"""

import streamlit as st
from app.logic.states import ChatState
from app.data import queries
from app.utils.helpers import get_categories


def item_search_method():
    """Display item search method selection."""
    st.subheader("Item - Search Method")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("🔢 By Item Number", use_container_width=True):
            st.session_state.state = ChatState.SEARCH_BY_ITEM_NUMBER
            st.rerun()
    
    with col2:
        if st.button("📂 By Category", use_container_width=True):
            st.session_state.state = ChatState.SEARCH_BY_CATEGORY
            st.rerun()
    
    with col3:
        if st.button("📝 By Description", use_container_width=True):
            st.session_state.state = ChatState.SEARCH_BY_DESCRIPTION
            st.rerun()
    
    if st.button("⬅️ Back to Main Menu"):
        st.session_state.state = ChatState.MAIN_MENU
        st.rerun()


def search_by_item_number(item_df):
    """Search by item number."""
    st.subheader("Search by Item Number")
    
    item_number = st.text_input("Enter Item Number", help="Enter the item number")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("🔍 Search", use_container_width=True):
            if not item_number:
                st.error("❌ Please enter an item number")
            else:
                result = queries.search_by_item_number(item_df, item_number)
                
                st.markdown("---")
                st.subheader("Search Results")
                
                if result.empty:
                    st.warning("No match found")
                    
                    # Fuzzy suggestions
                    suggestions = queries.get_fuzzy_matches(item_df, "Item", item_number)
                    if suggestions:
                        st.info("💡 Did you mean:")
                        for match, score in suggestions:
                            st.write(f"- **{match}** ({score}% similar)")
                else:
                    st.success(f"✅ Found {len(result)} record(s)")
                    st.dataframe(result, use_container_width=True)
    
    with col2:
        if st.button("⬅️ Back", use_container_width=True):
            st.session_state.state = ChatState.ITEM_SEARCH_METHOD
            st.rerun()


def search_by_category(item_df):
    """Search by category (dropdown)."""
    st.subheader("Search by Category (Dropdown)")
    
    categories = get_categories(item_df)
    
    if not categories:
        st.error("⚠️ No categories found in data")
    else:
        category = st.selectbox("Select Category", ["-- Select --"] + categories)
        st.caption(f"ℹ️ {len(categories)} category(ies) available")
        
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("🔍 Search", use_container_width=True):
                if category == "-- Select --":
                    st.error("❌ Please select a category")
                else:
                    result = queries.search_by_category(item_df, category)
                    
                    st.markdown("---")
                    st.subheader("Search Results")
                    
                    if result.empty:
                        st.warning("No records found")
                    else:
                        st.success(f"✅ Found {len(result)} records")
                        st.dataframe(result, use_container_width=True)
        
        with col2:
            if st.button("⬅️ Back", use_container_width=True):
                st.session_state.state = ChatState.ITEM_SEARCH_METHOD
                st.rerun()


def search_by_description(item_df):
    """Search by description (spaCy NLP)."""
    st.subheader("Search by Description")
    st.info("🧠 Using intelligent spaCy NLP matching")
    
    description = st.text_input(
        "Enter Description", 
        help="E.g., 'bearing SKF' or 'heater plate' - spaCy understands context!"
    )
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("🔍 Search", use_container_width=True):
            if not description:
                st.error("❌ Please enter a description")
            else:
                # Uses spaCy NLP vocabulary search!
                result = queries.search_by_description(item_df, description)
                
                st.markdown("---")
                st.subheader("Search Results")
                
                if result.empty:
                    st.warning("No matching descriptions found")
                    st.info("💡 Try broader terms like 'bearing' or 'heater'")
                else:
                    st.success(f"✅ Found {len(result)} record(s) using NLP matching")
                    st.dataframe(result, use_container_width=True)
    
    with col2:
        if st.button("⬅️ Back", use_container_width=True):
            st.session_state.state = ChatState.ITEM_SEARCH_METHOD
            st.rerun()