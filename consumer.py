import requests
import json
 
BASE_URL = "http://127.0.0.1:5000"

def get_all_devices():
    """GET /devices - Get all devices"""
    print("=" * 50)
    print("TEST: GET /devices (All Devices)")
    print("=" * 50)
 
    try:
        response = requests.get(f"{BASE_URL}/devices")
 
        print(f"Status Code: {response.status_code}")
        print("Response:")
        print(json.dumps(response.json(), indent=2))
 
        if response.status_code == 200:
            print("\nPASSED - Successfully retrieved all devices")
            return True
        else:
            print("\nFAILED - Unexpected status code")
            return False
 
    except requests.exceptions.ConnectionError:
        print("Could not connect to the API. Make sure the Flask app is running.")
        return False
    except Exception as e:
        print(f"Error: {e}")
        return False

def get_device_by_id(device_id):
    """GET /devices/<id> - Get one device"""
    print("\n" + "=" * 50)
    print(f"TEST: GET /devices/{device_id}")
    print("=" * 50)

    try:
        response = requests.get(f"{BASE_URL}/devices/{device_id}")

        print(f"Status Code: {response.status_code}")
        print("Response:")
        print(json.dumps(response.json(), indent=2))

        if response.status_code == 200:
            print(f"\nPASSED - Successfully retrieved device {device_id}")
            return True
        elif response.status_code == 404:
            print(f"\nDevice {device_id} not found")
            return False
        else:
            print("\nFAILED - Unexpected status code")
            return False

    except requests.exceptions.ConnectionError:
        print("Could not connect to the API. Make sure the Flask app is running.")
        return False
    except Exception as e:
        print(f"Error: {e}")
        return False

def add_device(owner):
    """POST /devices - Add a new device"""
    print("\n" + "=" * 50)
    print(f"TEST: POST /devices (Add Device: '{owner}')")
    print("=" * 50)
 
    payload = {"owner": owner}
    headers = {"Content-Type": "application/json"}
 
    try:
        response = requests.post(
            f"{BASE_URL}/devices",
            data=json.dumps(payload),
            headers=headers
        )
 
        print(f"Status Code: {response.status_code}")
        print("Response:")
        print(json.dumps(response.json(), indent=2))
 
        if response.status_code == 201:
            print("\nPASSED - Device successfully added")
            return True
        else:
            print("\nFAILED - Unexpected status code")
            return False
 
    except requests.exceptions.ConnectionError:
        print("Could not connect to the API. Make sure the Flask app is running.")
        return False
    except Exception as e:
        print(f"Error: {e}")
        return False
 
 
def add_device_missing_owner():
    """POST /devices - Test missing owner field"""
    print("\n" + "=" * 50)
    print("TEST: POST /devices (Missing Owner)")
    print("=" * 50)
 
    headers = {"Content-Type": "application/json"}
 
    try:
        response = requests.post(
            f"{BASE_URL}/devices",
            data=json.dumps({}),
            headers=headers
        )

        print(f"Status Code: {response.status_code}")
        print("Response:")
        print(json.dumps(response.json(), indent=2))

        if response.status_code == 400:
            print("\nPASSED - Correctly rejected missing owner")
            return True
        else:
            print("\nFAILED - Expected status 400")
            return False

    except requests.exceptions.ConnectionError:
        print("Could not connect to the API. Make sure the Flask app is running.")
        return False
    except Exception as e:
        print(f"Error: {e}")
        return False