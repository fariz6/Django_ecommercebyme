import requests

def track_order(awb_number):
    url = f"https://api.ship24.com/public/v1/trackers/{awb_number}"
    headers = {
        "Authorization": "YOUR_API_KEY_HERE"
    }

    response = requests.get(url, headers=headers)
    return response.json()
