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
 

 
def update_device_status(device_id, status):
    """PUT /devices/<id> - Update device status"""
    print("\n" + "=" * 50)
    print(f"TEST: PUT /devices/{device_id} (Update Status to '{status}')")
    print("=" * 50)
 
    payload = {"status": status}
    headers = {"Content-Type": "application/json"}
 
    try:
        response = requests.put(
            f"{BASE_URL}/devices/{device_id}",
            data=json.dumps(payload),
            headers=headers
        )
 
        print(f"Status Code: {response.status_code}")
        print("Response:")
        print(json.dumps(response.json(), indent=2))
 
        if response.status_code == 200:
            print(f"\nPASSED - Device {device_id} status updated to '{status}'")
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
 
 
def update_device_invalid_status(device_id):
    """PUT /devices/<id> - Test invalid status value"""
    print("\n" + "=" * 50)
    print(f"TEST: PUT /devices/{device_id} (Invalid Status)")
    print("=" * 50)
 
    payload = {"status": "online"}
    headers = {"Content-Type": "application/json"}
 
    try:
        response = requests.put(
            f"{BASE_URL}/devices/{device_id}",
            data=json.dumps(payload),
            headers=headers
        )
 
        print(f"Status Code: {response.status_code}")
        print("Response:")
        print(json.dumps(response.json(), indent=2))
 
        if response.status_code == 400:
            print("\nPASSED - Correctly rejected invalid status")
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
 
 
def update_device_missing_status(device_id):
    """PUT /devices/<id> - Test missing status field"""
    print("\n" + "=" * 50)
    print(f"TEST: PUT /devices/{device_id} (Missing Status)")
    print("=" * 50)
 
    headers = {"Content-Type": "application/json"}
 
    try:
        response = requests.put(
            f"{BASE_URL}/devices/{device_id}",
            data=json.dumps({}),
            headers=headers
        )
 
        print(f"Status Code: {response.status_code}")
        print("Response:")
        print(json.dumps(response.json(), indent=2))
 
        if response.status_code == 400:
            print("\nPASSED - Correctly returned 400 for missing status")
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
 

 
def delete_device(device_id):
    """DELETE /devices/<id> - Delete a device"""
    print("\n" + "=" * 50)
    print(f"TEST: DELETE /devices/{device_id}")
    print("=" * 50)
 
    try:
        response = requests.delete(
            f"{BASE_URL}/devices/{device_id}"
        )
 
        print(f"Status Code: {response.status_code}")
        print("Response:")
        print(json.dumps(response.json(), indent=2))
 
        if response.status_code == 200:
            print(f"\nPASSED - Device {device_id} successfully deleted")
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
 
 
def delete_device_not_found():
    """DELETE /devices/<id> - Test non-existent device"""
    print("\n" + "=" * 50)
    print("TEST: DELETE /devices/999 (Device Not Found)")
    print("=" * 50)
 
    try:
        response = requests.delete(
            f"{BASE_URL}/devices/999"
        )
 
        print(f"Status Code: {response.status_code}")
        print("Response:")
        print(json.dumps(response.json(), indent=2))
 
        if response.status_code == 404:
            print("\nPASSED - Correctly returned 404 for non-existent device")
            return True
        else:
            print("\nFAILED - Expected status 404")
            return False
 
    except requests.exceptions.ConnectionError:
        print("Could not connect to the API. Make sure the Flask app is running.")
        return False
    except Exception as e:
        print(f"Error: {e}")
        return False

 
if __name__ == "__main__":
 
    print("\nDEVICE MANAGEMENT API CONSUMER\n")
 
    # GET TESTS
    get_all_devices()
    get_device_by_id(1)
 
    # POST TESTS
    add_device("Room 5 - Pedro")
    add_device_missing_owner()
 
    # PUT TESTS
    update_device_status(1, "connected")
    update_device_status(1, "disconnected")
    update_device_invalid_status(1)
    update_device_missing_status(1)
 
    # DELETE TESTS
    delete_device(1)
    delete_device_not_found()
 
    print("\nALL CONSUMER TESTS COMPLETED")