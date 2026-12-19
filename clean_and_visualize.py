import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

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
print(f"\nNumber of duplicates: {messy.duplicated().sum()}")  


# === Clean Data === 
# convert sales to numeric
sales_numeric = pd.to_numeric(messy["sales"], errors="coerce")
print("Excluded sales:\n", messy[sales_numeric.isna() | (sales_numeric < 0)])
messy["sales"] = sales_numeric

# convert date to datetime
messy["date"] = pd.to_datetime(messy["date"], errors="coerce") 


# Fix whitespace in names
messy["product"] = messy["product"].str.strip().str.title() 

# Handle Missing values
messy["product"] = messy["product"].fillna("Unknown") 

# Fix invalid values 
messy.loc[messy["sales"] < 0, "sales"] = pd.NA 

# Standardize Region
messy["region"] = messy["region"].str.strip().str.title() 

header("Clean Data") 
print(messy.assign(date=messy["date"].dt.strftime("%b %d, %Y"))) # Jan 01, 2025

header("Shape and Types")
print(messy.shape) 
print(messy.dtypes)

header("Describe")
print(messy.describe())

header("Info") 
messy.info() 
print(messy.isna().sum())
print(f"\nNumber of duplicates: {messy.duplicated().sum()}")  

# === Visualize Data === 
fig, axes = plt.subplots(1, 3, figsize=(15, 5)) # 1 row, 3 columns 

# Total sales by product (bar)
by_product = messy.groupby("product")["sales"].sum(min_count=1)
axes[0].bar(by_product.index, by_product.values, color="steelblue") 
axes[0].set_xlim(-0.5, len(by_product) - 0.5) # keep products with no data visible
for i, total in enumerate(by_product):
    if pd.isna(total):
        axes[0].text(i, 0, "no data", ha="center", va="bottom")
axes[0].set_title("Sales by Product")
axes[0].set_xlabel("Product")
axes[0].set_ylabel("Sales")


# Daily Trend 
daily = messy.groupby("date")["sales"].sum(min_count=1)
axes[1].plot(daily.index, daily.values, marker="o", color="coral", linewidth=2) 
axes[1].xaxis.set_major_locator(mdates.DayLocator()) # one tick per day
axes[1].xaxis.set_major_formatter(mdates.DateFormatter("%b %d")) # Jan 01
axes[1].set_title("Daily Sales Trend (excludes invalid entries, Jan 4 -5)")
axes[1].set_xlabel("Date")
axes[1].set_ylabel("Sales ($)")
axes[1].grid(True, alpha=0.5) 
 

# Distributions
axes[2].hist(messy["sales"], bins=6, color="coral")
axes[2].set_title("Distribution by Sales")
axes[2].set_xlabel("Sales ($)")
axes[2].set_ylabel("Number of Sales")

plt.tight_layout()
plt.savefig("./images/data_visualizations.png")
plt.show()
