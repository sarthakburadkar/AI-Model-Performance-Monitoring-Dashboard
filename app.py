from flask import Flask, request, jsonify
import pandas as pd
import os

app = Flask(__name__)
file_path = 'model_performance.csv'

@app.route('/log_metrics', methods=['POST'])
def log_metrics():
    data = request.get_json()
    df = pd.DataFrame([data])
    if not os.path.exists(file_path):
        df.to_csv(file_path, index=False)
    else:
        df.to_csv(file_path, mode='a', header=False, index=False)
    return jsonify({"message": "Metrics logged successfully!"})

if __name__ == '__main__':
    app.run(debug=True)
