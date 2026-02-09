"""
Complete database queries for all 4 flows.
spaCy ONLY for description searches - everything else is simple/exact matching.
"""

import pandas as pd

# Try to import vocabulary builder (for descriptions only)
try:
    from app.nlp.vocabulary import get_vocab_builder
    VOCAB_AVAILABLE = True
except ImportError:
    VOCAB_AVAILABLE = False
    print("⚠️ spaCy not available - description search will use basic matching")


# ============================================================================
# SUPPLIER PART INFORMATION - Simple exact matching
# ============================================================================

def search_by_supplier_and_site(df, supplier, site):
    """Search by supplier and site (dropdown - exact match)."""
    if df.empty:
        return pd.DataFrame()
    return df[(df["SUPPLIER_NAME"] == supplier) & (df["SUPPLIER_SITE"] == site)]


def search_by_part_number(df, part_number):
    """Search by supplier part number (simple string match)."""
    if df.empty or "ITEM_NUMBER" not in df.columns:
        return pd.DataFrame()
    
    query = str(part_number).strip().upper()
    return df[df["ITEM_NUMBER"].astype(str).str.strip().str.upper() == query]


# ============================================================================
# PURCHASE ORDER - Simple exact matching
# ============================================================================

def search_by_po_number(df, po_number):
    """Search by PO number (simple string match)."""
    if df.empty or "PO_NUMBER" not in df.columns:
        return pd.DataFrame()
    
    query = str(po_number).strip().upper()
    return df[df["PO_NUMBER"].astype(str).str.strip().str.upper() == query]


def search_by_requisition(df, req_number):
    """Search by requisition number (simple string match)."""
    if df.empty or "REQUISITION_NUMBER" not in df.columns:
        return pd.DataFrame()
    
    query = str(req_number).strip().upper()
    return df[df["REQUISITION_NUMBER"].astype(str).str.strip().str.upper() == query]


# ============================================================================
# ITEM INFORMATION
# ============================================================================

def search_by_item_number(df, item_number):
    """Search by item number (simple string match)."""
    if df.empty or "Item" not in df.columns:
        return pd.DataFrame()
    
    query = str(item_number).strip().upper()
    return df[df["Item"].astype(str).str.strip().str.upper() == query]


def search_by_category(df, category):
    """Search by sourcing category (simple exact match from dropdown)."""
    if df.empty or "Sourcing_Category" not in df.columns:
        return pd.DataFrame()
    
    query = str(category).strip().upper()
    return df[df["Sourcing_Category"].astype(str).str.strip().str.upper() == query]


def search_by_description(df, description):
    """
    Search by description - USES spaCy NLP for intelligent matching!
    This is the ONLY function that uses spaCy.
    
    Args:
        df: Item DataFrame
        description: Description query
    
    Returns:
        Matching items ranked by relevance
    """
    if df.empty or "DESCRIPTION" not in df.columns:
        return pd.DataFrame()
    
    # Use spaCy vocabulary builder for intelligent search
    if VOCAB_AVAILABLE:
        try:
            print("🧠 Using spaCy NLP for description search...")
            vocab_builder = get_vocab_builder()
            return vocab_builder.search_by_description(df, description, threshold=60)
        except Exception as e:
            print(f"⚠️ spaCy search failed: {e}, using basic search")
    
    # Fallback: simple contains search (if spaCy not available)
    print("📝 Using basic description search...")
    query = str(description).strip().upper()
    return df[df["DESCRIPTION"].astype(str).str.upper().str.contains(query, na=False)]


# ============================================================================
# STOCK INFORMATION
# ============================================================================

def search_stock_by_item(df, item_number):
    """Search stock by item number (simple string match)."""
    if df.empty or "ITEM_NUMBER" not in df.columns:
        return pd.DataFrame()
    
    query = str(item_number).strip().upper()
    return df[df["ITEM_NUMBER"].astype(str).str.strip().str.upper() == query]


def search_stock_by_description(df, description):
    """
    Search stock by description - USES spaCy NLP for intelligent matching!
    This is the ONLY other function that uses spaCy.
    
    Args:
        df: Stock DataFrame
        description: Description query
    
    Returns:
        Matching stock items ranked by relevance
    """
    if df.empty or "ITEM_DESCRIPTION" not in df.columns:
        return pd.DataFrame()
    
    # Use spaCy vocabulary builder for intelligent search
    if VOCAB_AVAILABLE:
        try:
            print("🧠 Using spaCy NLP for stock description search...")
            vocab_builder = get_vocab_builder()
            # Temporarily rename column for vocab builder
            df_temp = df.rename(columns={"ITEM_DESCRIPTION": "DESCRIPTION"})
            result = vocab_builder.search_by_description(df_temp, description, threshold=60)
            return df.loc[result.index] if not result.empty else pd.DataFrame()
        except Exception as e:
            print(f"⚠️ spaCy search failed: {e}, using basic search")
    
    # Fallback: simple contains search
    print("📝 Using basic description search...")
    query = str(description).strip().upper()
    return df[df["ITEM_DESCRIPTION"].astype(str).str.upper().str.contains(query, na=False)]


def search_stock_by_location(df, location):
    """Search stock by location (simple exact match from dropdown)."""
    if df.empty or "SUBINVENTORY_CODE" not in df.columns:
        return pd.DataFrame()
    
    query = str(location).strip().upper()
    return df[df["SUBINVENTORY_CODE"].astype(str).str.strip().str.upper() == query]


# ============================================================================
# FUZZY MATCHING - Simple, no spaCy (for suggestions on failed searches)
# ============================================================================

def get_fuzzy_matches(df, column_name, query, top_n=5):
    """
    Get fuzzy matches for any column (uses rapidfuzz, NOT spaCy).
    Only for "Did you mean?" suggestions.
    
    Args:
        df: DataFrame
        column_name: Column to search
        query: Search query
        top_n: Number of suggestions
    
    Returns:
        List of (match, score) tuples
    """
    try:
        from rapidfuzz import fuzz, process
        
        if df.empty or column_name not in df.columns:
            return []
        
        all_values = df[column_name].dropna().unique()
        matches = process.extract(
            str(query),
            [str(v) for v in all_values],
            scorer=fuzz.ratio,
            limit=top_n
        )
        
        return [(match, score) for match, score, _ in matches if score >= 60]
    except ImportError:
        print("ℹ️ Install rapidfuzz for fuzzy suggestions: pip install rapidfuzz")
        return []


# ============================================================================
# VOCABULARY BUILDING - Uses spaCy, called ONCE at startup
# ============================================================================

def build_vocabulary(item_df):
    """
    Build custom vocabulary from item descriptions using spaCy.
    Called ONCE when app starts.
    
    Args:
        item_df: Item DataFrame with DESCRIPTION column
    
    Returns:
        Vocabulary dictionary (brands, part_types, specs, terms)
    """
    if not VOCAB_AVAILABLE:
        print("⚠️ spaCy not available - vocabulary building skipped")
        print("   Install: pip install spacy && python -m spacy download en_core_web_sm")
        return {}
    
    try:
        print("🔨 Building vocabulary from descriptions using spaCy...")
        vocab_builder = get_vocab_builder()
        descriptions = item_df["DESCRIPTION"].dropna().tolist()
        vocab = vocab_builder.build_vocabulary_from_descriptions(descriptions)
        print("✅ Vocabulary ready for intelligent description search!")
        return vocab
    except Exception as e:
        print(f"❌ Error building vocabulary: {e}")
        return {}