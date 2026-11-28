import requests
import json
 
BASE_URL = "http://127.0.0.1:5000"
 
def update_device_status(device_id, status):
    """PUT /devices/<id> - Update device status"""
    print("=" * 50)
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
            print(f"\n PASSED - Device {device_id} status updated to '{status}'")
            return True
        elif response.status_code == 404:
            print(f"\n  Device {device_id} not found")
            return False
        else:
            print("\n FAILED - Unexpected status code")
            return False
    except requests.exceptions.ConnectionError:
        print(" Could not connect to the API. Make sure the Flask app is running.")
        return False
    except Exception as e:
        print(f" Error: {e}")
        return False
 
 
def update_device_invalid_status(device_id):
    """PUT /devices/<id> - Test invalid status value"""
    print("\n" + "=" * 50)
    print(f"TEST: PUT /devices/{device_id} (Invalid Status)")
    print("=" * 50)
    
    payload = {"status": "online"}  # invalid value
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
            print("\n PASSED - Correctly rejected invalid status")
            return True
        else:
            print("\n FAILED - Expected status 400")
            return False
    except requests.exceptions.ConnectionError:
        print(" Could not connect to the API. Make sure the Flask app is running.")
        return False
    except Exception as e:
        print(f" Error: {e}")
        return False
 
 
def update_device_missing_status(device_id):
    """PUT /devices/<id> - Test missing status field"""
    print("\n" + "=" * 50)
    print(f"TEST: PUT /devices/{device_id} (Missing status)")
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
            print("\n PASSED - Correctly returned 400 for missing status")
            return True
        else:
            print("\n FAILED - Expected status 400")
            return False
    except requests.exceptions.ConnectionError:
        print(" Could not connect to the API. Make sure the Flask app is running.")
        return False
    except Exception as e:
        print(f" Error: {e}")
        return False
 
 
def update_device_not_found():
    """PUT /devices/<id> - Test 404 for non-existent device"""
    print("\n" + "=" * 50)
    print("TEST: PUT /devices/999 (Device Not Found)")
    print("=" * 50)
    
    payload = {"status": "connected"}
    headers = {"Content-Type": "application/json"}
    
    try:
        response = requests.put(
            f"{BASE_URL}/devices/999",
            data=json.dumps(payload),
            headers=headers
        )
        print(f"Status Code: {response.status_code}")
        print("Response:")
        print(json.dumps(response.json(), indent=2))
        
        if response.status_code == 404:
            print("\n PASSED - Correctly returned 404 for non-existent device")
            return True
        else:
            print("\n FAILED - Expected status 404")
            return False
    except requests.exceptions.ConnectionError:
        print(" Could not connect to the API. Make sure the Flask app is running.")
        return False
    except Exception as e:
        print(f" Error: {e}")
        return False
 
 
if __name__ == "__main__":
    print("\n CONSUMER: Testing PUT Endpoint\n")
    update_device_status(1, "connected")
    update_device_status(1, "disconnected")
    update_device_invalid_status(1)
    update_device_missing_status(1)
    update_device_not_found()
