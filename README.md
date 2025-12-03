# Scalable Data Pipeline for Satellite & GPS Telemetry

## 🚀 Project Overview
This project demonstrates a cloud-native automated workflow for processing simulated satellite telemetry. It utilizes **Infrastructure as a Service (IaaS)** on AWS to ingest raw data, process it using Python, and store structured JSON outputs. 

The system is designed to simulate a real-world scenario where high-volume satellite logs are offloaded to the cloud for processing, ensuring local machines are not bottlenecked.



[Image of AWS Data Pipeline Architecture Diagram]


## 🏗️ Architecture
* **AWS S3 (Data Lake):** Acts as the central storage for both raw input logs (`/input`) and processed GPS reports (`/output`).
* **AWS EC2 (Compute):** A t2.micro instance acting as the worker node that runs the processing logic.
* **AWS IAM (Security):** Implemented "Least Privilege" access using IAM Roles attached to the EC2 instance, eliminating the need for hardcoded API keys.
* **Python & Boto3 (Automation):** A custom script that automates the download, "AI-simulated" processing, and upload cycle.

## 🛠️ Technologies Used
* **Cloud Provider:** Amazon Web Services (AWS)
* **Compute:** EC2 (Amazon Linux 2023)
* **Storage:** S3 (Simple Storage Service)
* **Security:** IAM Roles, Security Groups
* **Language:** Python 3
* **SDK:** Boto3

## ⚙️ How It Works
1. **Ingestion:** Raw telemetry data (`.txt`) is uploaded to the S3 bucket.
2. **Processing:** The EC2 instance securely pulls the data using an IAM Role.
3. **Transformation:** The Python script parses the file, simulates an AI extraction process to generate GPS coordinates, and adds timestamps.
4. **Storage:** The final structured data is serialized to JSON and uploaded back to a separate S3 folder for analysis.

## 🔒 Security Features
* **No Hardcoded Credentials:** Uses IAM Instance Profiles instead of `AWS_ACCESS_KEY_ID`.
* **Network Security:** Security Groups configured to allow SSH access only from specific IP ranges and EC2 Instance Connect.
