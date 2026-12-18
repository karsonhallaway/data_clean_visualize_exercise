import pandas as pd
import matplotlib.pyplot as plt

messy = pd.DataFrame({
    "product": ["Widget A", "Widget B", "widget a", "Widget C", "Widget B",
                "Widget A", " Widget C", "Widget D", None, "Widget A"],
    "sales": ["150", "200", "175", "300", "200",
              "180", "250", "abc", "100", "-50"],
    "date": ["2025-01-01", "2025-01-01", "2025-01-02", "2025-01-02", "2025-01-03",
             "2025-01-03", "2025-01-04", "2025-01-04", "2025-01-05", "2025-01-05"],
    "region": ["North", "South", "north", "East", "South",
               "West", "east", "North", "South", "West"],
})

# === Inspect Data ===
def header(title):
    print("")
    print("-"*40)
    print(title.center(40))
    print("-"*40)

header("Raw Data") 
print(messy)

header("Shape & Types")
print(messy.shape)
print(messy.dtypes)

header("Describe")
print(messy.describe())

header("Info") 
messy.info() 
print(messy.isna().sum())
print(f"\nNumber of duplicates: {messy.duplicated()}")  


# === Clean Data === 
# 1. 
