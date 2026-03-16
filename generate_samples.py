"""Run this once to generate sample Excel files for testing."""
import pandas as pd

loads_data = {
    "Load ID": ["LD-001", "LD-002", "LD-003"],
    "Origin": ["Chicago, IL", "Dallas, TX", "Atlanta, GA"],
    "Destination": ["New York, NY", "Los Angeles, CA", "Miami, FL"],
    "Pickup Date": ["2026-03-20", "2026-03-21", "2026-03-22"],
    "Delivery Date": ["2026-03-23", "2026-03-25", "2026-03-24"],
    "Weight (lbs)": [20000, 35000, 15000],
    "Rate ($)": [2500, 4200, 1800],
}

carriers_data = {
    "Carrier Name": ["Swift Transport", "Eagle Freight", "Blue Line Carriers"],
    "Email": ["carrier1@example.com", "carrier2@example.com", "carrier3@example.com"],
}

pd.DataFrame(loads_data).to_excel("loads.xlsx", index=False)
pd.DataFrame(carriers_data).to_excel("carriers.xlsx", index=False)

print("Sample files created: loads.xlsx and carriers.xlsx")
