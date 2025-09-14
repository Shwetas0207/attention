#!/usr/bin/env python3
import requests
import json

API_BASE = "http://10.118.36.97:8000"

# Test ping
try:
    response = requests.get(f"{API_BASE}/ping")
    print("✅ Backend ping:", response.json())
except Exception as e:
    print("❌ Backend not running:", e)

# Test attendance marking
payload = {
    "employee_id": "EMP001",
    "name": "Test User",
    "latitude": 28.6139,
    "longitude": 77.2090
}

try:
    response = requests.post(f"{API_BASE}/mark-attendance", json=payload)
    print("✅ Attendance response:", response.json())
except Exception as e:
    print("❌ Attendance error:", e)