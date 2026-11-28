import requests
import json
 
BASE_URL = "http://127.0.0.1:5000"
 
test_device_id = None
results = []
 
 
def check_result(response, expected):
    print(f"Status Code: {response.status_code}")
    print("Response:")
 
    try:
        print(json.dumps(response.json(), indent=2))
    except ValueError:
        print(response.text)
 
    if response.status_code == expected:
        print(f"\nPASSED - Expected status {expected}")
        return True
    else:
        print(f"\nFAILED - Expected {expected}, got {response.status_code}")
        return False
 

 
def test_01():
    print("\nTEST 1: GET /devices")
 
    response = requests.get(f"{BASE_URL}/devices")
    return check_result(response, 200)
 
 
def test_02():
    print("\nTEST 2: GET /devices/1")
 
    response = requests.get(f"{BASE_URL}/devices/1")
    return check_result(response, 200)
 
 
def test_03():
    print("\nTEST 3: GET /devices/9999")
 
    response = requests.get(f"{BASE_URL}/devices/9999")
    return check_result(response, 404)
 
 
def test_04():
    print("\nTEST 4: GET /devices/abc")
 
    response = requests.get(f"{BASE_URL}/devices/abc")
    return check_result(response, 404)
 

 
def test_05():
    global test_device_id
 
    print("\nTEST 5: POST /devices (Create TEST-3)")
 
    payload = {
        "owner": "TEST-3"
    }
 
    response = requests.post(
        f"{BASE_URL}/devices",
        json=payload
    )
 
    print(f"Status Code: {response.status_code}")
    print("Response:")
 
    try:
        print(json.dumps(response.json(), indent=2))
    except ValueError:
        print(response.text)
 
    if response.status_code == 201:
        test_device_id = response.json()["device_id"]
        print("\nPASSED - Device created")
        print(f"Generated Device ID: {test_device_id}")
        return True
 
    print("\nFAILED - Device creation unsuccessful")
    return False
 
 
def test_06():
    print("\nTEST 6: POST /devices (Empty Body)")
 
    response = requests.post(
        f"{BASE_URL}/devices",
        json={}
    )
 
    return check_result(response, 400)
 
 
def test_07():
    print("\nTEST 7: POST /devices (Missing Owner)")
 
    payload = {
        "status": "connected"
    }
 
    response = requests.post(
        f"{BASE_URL}/devices",
        json=payload
    )
 
    return check_result(response, 400)
 
 
def test_08():
    print("\nTEST 8: POST /devices (Text in Number Field)")
 
    print("SKIPPED - Original API has no numeric input field.")
    return None
 
 
def test_09():
    print("\nTEST 9: POST /devices (Forbidden Status)")
 
    payload = {
        "owner": "TEST-3",
        "status": "online"
    }
 
    response = requests.post(
        f"{BASE_URL}/devices",
        json=payload
    )
 
    print("NOTE: Original API ignores supplied status and uses disconnected.")
    return check_result(response, 201)
 

 
def test_10():
    print(f"\nTEST 10: PUT /devices/{test_device_id}")
 
    payload = {
        "status": "connected"
    }
 
    response = requests.put(
        f"{BASE_URL}/devices/{test_device_id}",
        json=payload
    )
 
    return check_result(response, 200)
 
 
def test_11():
    print("\nTEST 11: PUT /devices/9999")
 
    payload = {
        "status": "connected"
    }
 
    response = requests.put(
        f"{BASE_URL}/devices/9999",
        json=payload
    )
 
    return check_result(response, 404)
 
 
def test_12():
    print(f"\nTEST 12: PUT /devices/{test_device_id} (Only One Field)")
 
    payload = {
        "status": "disconnected"
    }
 
    response = requests.put(
        f"{BASE_URL}/devices/{test_device_id}",
        json=payload
    )
 
    print("NOTE: Original API requires only status, so one field is valid.")
    return check_result(response, 200)
 

 
def test_13():
    print(f"\nTEST 13: PATCH /devices/{test_device_id}")
 
    response = requests.patch(
        f"{BASE_URL}/devices/{test_device_id}",
        json={"status": "connected"}
    )
 
    print("NOTE: Original API does not implement PATCH.")
    return check_result(response, 405)
 
 
def test_14():
    print(f"\nTEST 14: PATCH /devices/{test_device_id} (Empty Body)")
 
    response = requests.patch(
        f"{BASE_URL}/devices/{test_device_id}",
        json={}
    )
 
    print("NOTE: Original API does not implement PATCH.")
    return check_result(response, 405)
 
 
def test_15():
    print("\nTEST 15: PATCH /devices/9999")
 
    response = requests.patch(
        f"{BASE_URL}/devices/9999",
        json={"status": "connected"}
    )
 
    print("NOTE: Original API does not implement PATCH.")
    return check_result(response, 405)
 

 
def test_16():
    print(f"\nTEST 16: DELETE /devices/{test_device_id}")
 
    response = requests.delete(
        f"{BASE_URL}/devices/{test_device_id}"
    )
 
    return check_result(response, 200)
 
 
def test_17():
    print(f"\nTEST 17: GET /devices/{test_device_id} (Deleted Device)")
 
    response = requests.get(
        f"{BASE_URL}/devices/{test_device_id}"
    )
 
    return check_result(response, 404)
 
 
def test_18():
    print("\nTEST 18: DELETE /devices/9999")
 
    response = requests.delete(
        f"{BASE_URL}/devices/9999"
    )
 
    return check_result(response, 404)
 
 
def test_19():
    print(f"\nTEST 19: DELETE /devices/{test_device_id} (Delete Again)")
 
    response = requests.delete(
        f"{BASE_URL}/devices/{test_device_id}"
    )
 
    return check_result(response, 404)
 
 
# ==============================
# MAIN PROGRAM
# ==============================
 
if __name__ == "__main__":
 
    print("\nDEVICE MANAGEMENT API")
    print("19 REQUIRED TEST CASES")
    print("=" * 50)
 
    tests = [
        test_01,
        test_02,
        test_03,
        test_04,
        test_05,
        test_06,
        test_07,
        test_08,
        test_09,
        test_10,
        test_11,
        test_12,
        test_13,
        test_14,
        test_15,
        test_16,
        test_17,
        test_18,
        test_19
    ]
 
    try:
        for test in tests:
 
            # Skip dependent tests if POST did not create a device
            if test.__name__ in [
                "test_10", "test_12", "test_13",
                "test_14", "test_16", "test_17", "test_19"
            ] and test_device_id is None:
                print(f"\n{test.__name__}: SKIPPED - No test device ID")
                results.append(None)
                continue
 
            results.append(test())
 
    except requests.exceptions.ConnectionError:
        print("\nERROR: Could not connect to Flask API.")
        print("Make sure app.py is running.")
 
    except Exception as e:
        print(f"\nERROR: {e}")
 
    # ==============================
    # FINAL SUMMARY
    # ==============================
 
    passed = results.count(True)
    failed = results.count(False)
    skipped = results.count(None)
 
    print("\n" + "=" * 50)
    print("FINAL TEST SUMMARY")
    print("=" * 50)
 
    print(f"Total Test Cases: 19")
    print(f"Passed: {passed}")
    print(f"Failed: {failed}")
    print(f"Skipped: {skipped}")
 
    print("=" * 50)