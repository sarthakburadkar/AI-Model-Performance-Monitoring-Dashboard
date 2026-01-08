import csv
import random
import datetime
import os

# File to store data
csv_file = "model_performance.csv"

# Models, versions, dataset
models = ["SVM", "Random Forest", "Logistic Regression", "XGBoost"]
versions = ["v1", "v2", "v3"]
dataset_name = "Phishing Data"

# Historical period: Jan 2022 to Dec 2025, monthly
start_date = datetime.date(2022,1,1)
end_date = datetime.date(2025,12,31)
delta = datetime.timedelta(days=30)

historical_rows = []
current = start_date

# Simulate gradually improving metrics per model
model_trends = {model: {"accuracy": 0.85, "precision":0.80, "recall":0.75, "f1":0.78} for model in models}

while current <= end_date:
    model = random.choice(models)
    trend = model_trends[model]
    
    # Slightly improve metrics over time
    trend["accuracy"] = min(trend["accuracy"] + random.uniform(0.001,0.01), 0.99)
    trend["precision"] = min(trend["precision"] + random.uniform(0.001,0.01), 0.99)
    trend["recall"] = min(trend["recall"] + random.uniform(0.001,0.01), 0.98)
    trend["f1"] = min(trend["f1"] + random.uniform(0.001,0.01), 0.98)
    
    historical_rows.append({
        "Date": current.strftime("%Y-%m-%d"),
        "Model_Name": model,
        "Accuracy": round(trend["accuracy"],3),
        "Precision": round(trend["precision"],3),
        "Recall": round(trend["recall"],3),
        "F1_Score": round(trend["f1"],3),
        "Training_Time": random.randint(30,150),
        "Dataset_Used": dataset_name,
        "Version": random.choice(versions)
    })
    current += delta

# Write to CSV
with open(csv_file, "w", newline="") as f:
    fieldnames = ["Date","Model_Name","Accuracy","Precision","Recall",
                  "F1_Score","Training_Time","Dataset_Used","Version"]
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(historical_rows)

print(f"Historical data generated from {start_date} to {end_date} with consistent models and versions.")
