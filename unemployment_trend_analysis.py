import pandas as pd
import matplotlib.pyplot as plt

# Load Dataset
df = pd.read_csv("Unemployment_Rate_upto_11_2020.csv")

# Remove extra spaces from column names
df.columns = df.columns.str.strip()

# Convert Date column
df["Date"] = pd.to_datetime(df["Date"], dayfirst=True)

# Dataset Information
print("Dataset Shape:", df.shape)
print("\nFirst 5 Rows:")
print(df.head())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nSummary Statistics:")
print(df.describe())

# Graph 1 - Monthly Average Unemployment
df["Month"] = df["Date"].dt.strftime("%b")

month_order = [
    "Jan","Feb","Mar","Apr","May","Jun",
    "Jul","Aug","Sep","Oct","Nov","Dec"
]

monthly_avg = (
    df.groupby("Month")["Estimated Unemployment Rate (%)"]
      .mean()
      .reindex(month_order)
)

plt.figure(figsize=(10,5))
plt.plot(monthly_avg.index, monthly_avg.values, marker="o")
plt.title("Monthly Average Unemployment Rate")
plt.xlabel("Month")
plt.ylabel("Unemployment Rate (%)")
plt.grid(True)
plt.tight_layout()
plt.savefig("monthly_average.png")
plt.show()


# Graph 2 - Top 10 States
top10 = (
    df.groupby("Region")["Estimated Unemployment Rate (%)"]
      .mean()
      .sort_values(ascending=False)
      .head(10)
)

plt.figure(figsize=(10,5))
plt.bar(top10.index, top10.values)
plt.xticks(rotation=45)
plt.title("Top 10 States by Average Unemployment")
plt.xlabel("State")
plt.ylabel("Average Unemployment Rate (%)")
plt.tight_layout()
plt.savefig("top10_states.png")
plt.show()


# Graph 3 - Employment vs Unemployment

plt.figure(figsize=(8,5))
plt.scatter(
    df["Estimated Employed"],
    df["Estimated Unemployment Rate (%)"]
)
plt.title("Employment vs Unemployment")
plt.xlabel("Estimated Employed")
plt.ylabel("Unemployment Rate (%)")
plt.grid(True)
plt.tight_layout()
plt.savefig("employment_vs_unemployment.png")
plt.show()

# Graph 4 - Urban vs Rural
area = (
    df.groupby("Area")["Estimated Unemployment Rate (%)"]
      .mean()
)

plt.figure(figsize=(6,5))
plt.bar(area.index, area.values)
plt.title("Average Unemployment Rate by Area")
plt.xlabel("Area")
plt.ylabel("Average Unemployment Rate (%)")
plt.tight_layout()
plt.savefig("area_comparison.png")
plt.show()

# Results

print("\nAverage Unemployment Rate:",
      round(df["Estimated Unemployment Rate (%)"].mean(),2), "%")

print("\nState with Highest Average Unemployment:")
print(
    df.groupby("Region")["Estimated Unemployment Rate (%)"]
      .mean()
      .idxmax()
)

print("\nState with Lowest Average Unemployment:")
print(
    df.groupby("Region")["Estimated Unemployment Rate (%)"]
      .mean()
      .idxmin()
)

print("\nProject Completed Successfully!")