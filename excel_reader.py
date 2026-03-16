import pandas as pd

REQUIRED_LOAD_COLUMNS = {"Load ID", "Origin", "Destination", "Pickup Date", "Delivery Date", "Weight (lbs)", "Rate ($)"}
REQUIRED_CARRIER_COLUMNS = {"Carrier Name", "Email"}


def read_loads(filepath: str) -> list[dict]:
    """Read loads from an Excel file and return a list of dicts."""
    df = pd.read_excel(filepath)
    missing = REQUIRED_LOAD_COLUMNS - set(df.columns)
    if missing:
        raise ValueError(f"loads.xlsx is missing columns: {missing}")
    df = df.dropna(subset=["Load ID", "Origin", "Destination"])
    return df.to_dict(orient="records")


def read_carriers(filepath: str) -> list[dict]:
    """Read carriers from an Excel file and return a list of dicts."""
    df = pd.read_excel(filepath)
    missing = REQUIRED_CARRIER_COLUMNS - set(df.columns)
    if missing:
        raise ValueError(f"carriers.xlsx is missing columns: {missing}")
    df = df.dropna(subset=["Email"])
    return df.to_dict(orient="records")
