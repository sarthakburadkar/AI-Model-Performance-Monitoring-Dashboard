import subprocess
import time
import os

# Start Flask server
print("Starting Flask server...")
flask_process = subprocess.Popen(["python", "app.py"])

# Wait for Flask to start
time.sleep(3)   # give Flask time to start

print("Flask started. Starting metric logger...")

# Start logger in infinite loop (continuous data)
logger_process = subprocess.Popen(["python", "scripts/send_metrics.py"])

try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    print("Shutting down processes...")
    flask_process.terminate()
    logger_process.terminate()
