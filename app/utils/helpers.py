"""Helper functions for all dropdown options."""

def get_suppliers(df):
    """Get unique suppliers."""
    if df.empty or "SUPPLIER_NAME" not in df.columns:
        return []
    return sorted(df["SUPPLIER_NAME"].dropna().unique().tolist())


def get_sites(df, supplier):
    """Get sites for a supplier."""
    if df.empty or "SUPPLIER_SITE" not in df.columns:
        return []
    filtered = df[df["SUPPLIER_NAME"] == supplier]
    return sorted(filtered["SUPPLIER_SITE"].dropna().unique().tolist())


def get_categories(df):
    """Get unique item categories."""
    if df.empty or "Sourcing_Category" not in df.columns:
        return []
    return sorted(df["Sourcing_Category"].dropna().unique().tolist())


def get_locations(df):
    """Get unique stock locations/subinventories."""
    if df.empty or "SUBINVENTORY_CODE" not in df.columns:
        return []
    return sorted(df["SUBINVENTORY_CODE"].dropna().unique().tolist())


'''def get_organizations(df):
    """Get unique organizations from stock."""
    if df.empty or "ORGANIZATION_CODE" not in df.columns:
        return []
    return sorted(df["ORGANIZATION_CODE"].dropna().unique().tolist())'''