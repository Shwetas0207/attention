import requests
from datetime import datetime

# Replace with your sheet.best API endpoint
SHEET_URL = "https://api.sheetbest.com/sheets/53f961b3-7562-4447-8cae-0470767e92bc"

def append_user_row(user_id, name):
    try:
        data = {"user_id": user_id, "name": name}
        response = requests.post(SHEET_URL, json=data)
        if response.status_code == 200:
            return True
        else:
            print(f"Error storing user: {response.text}")
            return False
    except Exception as e:
        print(f"Exception: {e}")
        return False

def append_attendance_row(user_id, action, status, lat, lon):
    try:
        now = datetime.now()
        data = {
            "user_id": user_id,
            "action": action,
            "date": now.strftime("%Y-%m-%d"),
            "time": now.strftime("%H:%M:%S"),
            "status": status,
            "lat": str(lat),
            "lon": str(lon)
        }
        response = requests.post(SHEET_URL, json=data)
        if response.status_code == 200:
            return True
        else:
            print(f"Error storing attendance: {response.text}")
            return False
    except Exception as e:
        print(f"Exception: {e}")
        return False
