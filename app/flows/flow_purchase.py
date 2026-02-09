"""Purchase Order Information Flow"""

import streamlit as st
from app.logic.states import ChatState
from app.data import queries


def po_search_method():
    """Display PO search method selection."""
    st.subheader("Purchase Order - Search Method")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("📋 By PO Number", use_container_width=True):
            st.session_state.state = ChatState.SEARCH_BY_PO
            st.rerun()
    
    with col2:
        if st.button("📝 By Requisition Number", use_container_width=True):
            st.session_state.state = ChatState.SEARCH_BY_REQUISITION
            st.rerun()
    
    if st.button("⬅️ Back to Main Menu"):
        st.session_state.state = ChatState.MAIN_MENU
        st.rerun()


def search_by_po(purchase_df):
    """Search by PO number."""
    st.subheader("Search by PO Number")
    
    po_number = st.text_input("Enter PO Number", help="Enter the purchase order number")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("🔍 Search", use_container_width=True):
            if not po_number:
                st.error("❌ Please enter a PO number")
            else:
                result = queries.search_by_po_number(purchase_df, po_number)
                
                st.markdown("---")
                st.subheader("Search Results")
                
                if result.empty:
                    st.warning("No match found")
                    
                    # Fuzzy suggestions
                    suggestions = queries.get_fuzzy_matches(purchase_df, "PO_NUMBER", po_number)
                    if suggestions:
                        st.info("💡 Did you mean:")
                        for match, score in suggestions:
                            st.write(f"- **{match}** ({score}% similar)")
                else:
                    st.success(f"✅ Found {len(result)} record(s)")
                    st.dataframe(result, use_container_width=True)
    
    with col2:
        if st.button("⬅️ Back", use_container_width=True):
            st.session_state.state = ChatState.PO_SEARCH_METHOD
            st.rerun()


def search_by_requisition(purchase_df):
    """Search by requisition number."""
    st.subheader("Search by Requisition Number")
    
    req_number = st.text_input("Enter Requisition Number", help="Enter the requisition number")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("🔍 Search", use_container_width=True):
            if not req_number:
                st.error("❌ Please enter a requisition number")
            else:
                result = queries.search_by_requisition(purchase_df, req_number)
                
                st.markdown("---")
                st.subheader("Search Results")
                
                if result.empty:
                    st.warning("No match found")
                    
                    # Fuzzy suggestions
                    suggestions = queries.get_fuzzy_matches(purchase_df, "REQUISITION_NUMBER", req_number)
                    if suggestions:
                        st.info("💡 Did you mean:")
                        for match, score in suggestions:
                            st.write(f"- **{match}** ({score}% similar)")
                else:
                    st.success(f"✅ Found {len(result)} record(s)")
                    st.dataframe(result, use_container_width=True)
    
    with col2:
        if st.button("⬅️ Back", use_container_width=True):
            st.session_state.state = ChatState.PO_SEARCH_METHOD
            st.rerun()