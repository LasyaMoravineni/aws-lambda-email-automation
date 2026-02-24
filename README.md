# 📧 AWS Lambda Email Notification Automation

A serverless email notification system built using AWS Lambda and SNS to automate team communication based on defined events.

---

## 🚀 Overview

This project demonstrates how to build an event-driven automation workflow using AWS services.

The Lambda function processes structured input events and triggers email notifications using Amazon SNS, eliminating manual communication workflows.

---

## 🏗 Architecture Flow

Event Trigger  
⬇  
AWS Lambda Function  
⬇  
SNS Topic  
⬇  
Email Notification Sent to Subscribers  

---

## 🧰 Technologies Used

- Python
- AWS Lambda
- Amazon SNS
- JSON Event Configuration

---

## 📁 Project Structure


aws-lambda-email-automation/
│
├── lambda_function.py # Main Lambda logic
├── sre-access-democonnect-dummy.json # Sample event payload
└── .gitignore


---

## ⚙️ How It Works

1. An event is triggered (manual or automated).
2. Lambda function processes the input JSON.
3. Message is formatted dynamically.
4. SNS topic publishes the message.
5. Subscribed email recipients receive notification.

---

## 📌 Key Features

- Serverless execution (no infrastructure management)
- Event-driven automation
- JSON-based configuration
- Scalable notification mechanism
- Reduced manual communication effort

---

## 🧠 Learning Outcomes

- Implemented serverless architecture using AWS Lambda
- Integrated SNS for automated notifications
- Handled structured event data processing
- Designed automation workflow using cloud-native services

---
