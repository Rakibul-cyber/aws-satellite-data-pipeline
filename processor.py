import boto3
import json
import time
import random
from datetime import datetime

# CONFIGURATION
BUCKET_NAME = 'satellite-project-rakib-2025' 
INPUT_FILE = 'raw-satellite-data.txt'
OUTPUT_FILE = 'processed_gps_report.json'

def process_data():
    s3 = boto3.client('s3')

    print(f"[{datetime.now()}] Connecting to S3...")
    
    try:
        # 1. Download the raw data
        s3.download_file(BUCKET_NAME, INPUT_FILE, '/tmp/local_data.txt')
        print("Data downloaded successfully.")

        # 2. Simulate "AI Processing" and GPS Extraction
        # In a real job, you would use libraries like NumPy or Pillow here.
        print("Analyzing satellite telemetry...")
        time.sleep(2) # Simulating heavy processing
        
        # Generates random GPS coordinates (Simulating extraction)
        processed_data = {
            "satellite_id": "SAT-X99",
            "timestamp": str(datetime.now()),
            "status": "OPTIMAL",
            "detected_coordinates": {
                "latitude": round(random.uniform(-90.0, 90.0), 6),
                "longitude": round(random.uniform(-180.0, 180.0), 6)
            },
            "ai_confidence_score": "98.5%"
        }

        # 3. Save processed data to JSON
        with open('/tmp/report.json', 'w') as f:
            json.dump(processed_data, f, indent=4)

        # 4. Upload the result back to S3
        s3.upload_file('/tmp/report.json', BUCKET_NAME, OUTPUT_FILE)
        print(f"Success! Report uploaded to s3://{BUCKET_NAME}/{OUTPUT_FILE}")

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    process_data()