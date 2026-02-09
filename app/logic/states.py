"""Complete state definitions for all 4 flows."""

from enum import Enum

class ChatState(str, Enum):
    """Application states for all flows."""
    
    # Main
    MAIN_MENU = "MAIN_MENU"
    LOGIN = "LOGIN"
    EXIT = "EXIT"
    
    # 1. Supplier Part Information
    SUPPLIER_SEARCH_METHOD = "SUPPLIER_SEARCH_METHOD"
    SEARCH_BY_SITE = "SEARCH_BY_SITE"
    SEARCH_BY_PART = "SEARCH_BY_PART"
    
    # 2. Purchase Order Information
    PO_SEARCH_METHOD = "PO_SEARCH_METHOD"
    SEARCH_BY_PO = "SEARCH_BY_PO"
    SEARCH_BY_REQUISITION = "SEARCH_BY_REQUISITION"
    
    # 3. Item Information
    ITEM_SEARCH_METHOD = "ITEM_SEARCH_METHOD"
    SEARCH_BY_ITEM_NUMBER = "SEARCH_BY_ITEM_NUMBER"
    SEARCH_BY_CATEGORY = "SEARCH_BY_CATEGORY"
    SEARCH_BY_DESCRIPTION = "SEARCH_BY_DESCRIPTION"
    
    # 4. Stock Information
    STOCK_SEARCH_METHOD = "STOCK_SEARCH_METHOD"
    SEARCH_STOCK_BY_ITEM = "SEARCH_STOCK_BY_ITEM"
    SEARCH_STOCK_BY_DESC = "SEARCH_STOCK_BY_DESC"
    SEARCH_STOCK_BY_LOCATION = "SEARCH_STOCK_BY_LOCATION"