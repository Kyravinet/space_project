import pandas as pd

# Column names for Kp dataset
columns = [
    "year","month","day","days","days_m","BSR","dB",
    "Kp1","Kp2","Kp3","Kp4","Kp5","Kp6","Kp7","Kp8",
    "ap1","ap2","ap3","ap4","ap5","ap6","ap7","ap8",
    "Ap","SN","F107obs","F107adj","D"
]

# Load the dataset, skipping comments
data = pd.read_csv(
    "kp_data.txt",
    sep=r"\s+",
    comment="#",
    names=columns,
    engine="python"
)

# Keep only the years 2018 and 2019
data = data[(data["year"] == 2018) | (data["year"] == 2019)]

# Calculate daily max Kp
data["max_kp"] = data[["Kp1","Kp2","Kp3","Kp4","Kp5","Kp6","Kp7","Kp8"]].max(axis=1)

# Identify auroral days (Kp >= 4)
data["aurora"] = data["max_kp"] >= 4

# Compute statistics per year
stats = data.groupby("year").agg(
    total_days=("day", "count"),
    aurora_days=("aurora", "sum")
)
stats["percent_aurora_days"] = (stats["aurora_days"] / stats["total_days"]) * 100

# Save cleaned data for Excel
data.to_csv("kp_2018_2019_daily.csv", index=False)

# Save yearly summary statistics
stats.to_csv("kp_2018_2019_summary.csv")

print("Daily Kp data saved to kp_2018_2019_daily.csv")
print("Yearly statistics saved to kp_2018_2019_summary.csv")
print(stats)