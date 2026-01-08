import pandas as pd
import numpy as np

# Generate date range for multiple years
dates = pd.date_range(start="2022-01-01", end="2025-12-31", freq="D")

np.random.seed(42)

data = {
    "date": dates,
    "total_users": np.random.randint(50, 500, len(dates)),
    "average_score": np.random.uniform(40, 95, len(dates)),
    "pass_rate": np.random.uniform(0.4, 0.95, len(dates)),
}

df = pd.DataFrame(data)

# Save as CSV
df.to_csv("model_performance.csv", index=False)

print("CSV generated successfully for years 2022–2025!")
