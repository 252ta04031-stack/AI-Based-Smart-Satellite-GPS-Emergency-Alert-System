import time
from datetime import datetime

print("========================================")
print(" SMART SATELLITE EMERGENCY GPS TRACKER ")
print("========================================")

# Simulated rider information
rider_name = "HI Family Member"
bike_id = "BIKE-2026-001"

# Simulated GPS location
latitude = 21.1702
longitude = 72.8311
city = "Surat Outskirts"

print("\nMonitoring bike status...")
time.sleep(2)

# Simulated accident detection
accident_detected = True

if accident_detected:
    print("\nACCIDENT DETECTED!")
    print("Time:", datetime.now().strftime("%d-%m-%Y %H:%M:%S"))

    print("\nCollecting GPS coordinates...")
    time.sleep(1)

    print(f"Location : {city}")
    print(f"Latitude : {latitude}")
    print(f"Longitude: {longitude}")

    print("\nConnecting to satellite...")
    time.sleep(2)

    print("Satellite connection established.")
    print("Sending emergency alert...")

    emergency_services = [
        "Police Control Room",
        "Ambulance Service",
        "Family Member 1",
        "Family Member 2"
    ]

    for service in emergency_services:
        print(f"Alert sent to: {service}")
        time.sleep(1)

    print("\nEmergency message:")
    print("--------------------------------")
    print(f"Rider : {rider_name}")
    print(f"Bike ID : {bike_id}")
    print("Status : Accident Detected")
    print(f"Location : {city}")
    print("Emergency assistance required immediately.")
    print("--------------------------------")

else:
    print("No accident detected. Ride safely.")

print("\nSimulation Completed.")
