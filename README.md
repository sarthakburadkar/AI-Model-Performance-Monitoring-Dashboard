# AI Model Performance Monitoring Dashboard

## Overview
This project is a Python-based system to monitor and analyze machine learning model performance metrics such as Accuracy, Precision, Recall, F1-score, and Training Time.

It simulates multiple model runs, logs performance metrics, and visualizes trends using a Power BI dashboard.

## Tech Stack
- Python
- Flask
- Pandas, NumPy, Scikit-learn
- Power BI

## Features
- Automated dataset and history generation
- Centralized metric logging
- Model performance tracking across runs
- Interactive Power BI dashboard for KPI analysis

## Project Structure
- app.py – Core Flask application
- scripts/ – Dataset generation and metric logging
- data/ – Stored model performance metrics
- powerbi/ – Power BI dashboard file

## How to Run
1. Install dependencies:
   pip install -r requirements.txt
2. Run the pipeline:
   python run_all.py
3. Launch Flask app:
   python app.py

## Output
- model_performance.csv containing model metrics
- Interactive Power BI dashboard for visualization
