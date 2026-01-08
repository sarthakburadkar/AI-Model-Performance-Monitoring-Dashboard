import requests
import random
from datetime import datetime
import time
import csv
import os

# Models consistent with historical data
models = ['SVM', 'Random Forest', 'Logistic Regression', 'XGBoost']
versions = ['v1', 'v2', 'v3']  # only 3 versions now
dataset_name = "Phishing Data"

# Number of entries to generate
num_entries = 20

# CSV file to append (optional, for Power BI)
csv_file = "model_performance.csv"

for i in range(num_entries):
    today = datetime.now().date().strftime("%Y-%m-%d")
    
    metrics = {
        "Date": today,
        "Model_Name": random.choice(models),
        "Accuracy": round(random.uniform(0.85, 0.99), 3),
        "Precision": round(random.uniform(0.80, 0.99), 3),
        "Recall": round(random.uniform(0.75, 0.98), 3),
        "F1_Score": round(random.uniform(0.78, 0.98), 3),
        "Training_Time": random.randint(30, 150),
        "Dataset_Used": dataset_name,
        "Version": random.choice(versions)
    }

    # Send to Flask endpoint
    try:
        response = requests.post("http://127.0.0.1:5000/log_metrics", json=metrics)
        print(f"Entry {i+1}: {response.json()}")
    except Exception as e:
        print(f"Entry {i+1}: Failed to send - {e}")

    # Append to CSV for Power BI (optional)
    file_exists = os.path.exists(csv_file)
    with open(csv_file, "a", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=[
            "Date","Model_Name","Accuracy","Precision","Recall",
            "F1_Score","Training_Time","Dataset_Used","Version"
        ])
        if not file_exists:
            writer.writeheader()
        writer.writerow(metrics)

    time.sleep(0.5)  # 0.5 second delay
