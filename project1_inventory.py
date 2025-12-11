##############################################################
# Project 1: Network Device Inventory Automation (Final Build)
# Supports: Real Devices + Simulation Mode
# Author: Zeeshan javed
##############################################################

from netmiko import ConnectHandler
import pandas as pd

# -----------------------------------------------------------
# CONFIG: Turn simulation ON or OFF
# simulation = True  → No real devices needed
# simulation = False → Real switches/routers required
# -----------------------------------------------------------
simulation = True

# -----------------------------------------------------------
# Device List
# -----------------------------------------------------------
devices = [
    {"hostname": "Switch1", "IP": "192.168.1.10", "username": "admin", "password": "admin123"},
    {"hostname": "Router1", "IP": "192.168.1.11", "username": "admin", "password": "admin123"},
    {"hostname": "Firewall1", "IP": "192.168.1.12", "username": "admin", "password": "admin123"}
]

# -----------------------------------------------------------
# SIMULATION OUTPUT FOR TESTING
# -----------------------------------------------------------
fake_output = """
Cisco IOS Software
Model: 2960
Version: 15.2
Uptime: 5 days, 4 hours
"""

# -----------------------------------------------------------
# MAIN SCRIPT
# -----------------------------------------------------------
device_data = []

print("\nStarting Network Inventory Scan...\n")

for device in devices:
    print(f"Checking {device['hostname']}...")

    if simulation:
        # Simulation Mode (no real devices required)
        output = fake_output
        print(f"SIMULATED DATA RECEIVED from {device['hostname']}")
    
    else:
        # REAL DEVICE MODE
        try:
            connection = ConnectHandler(
                device_type="cisco_ios",
                host=device["IP"],
                username=device["username"],
                password=device["password"]
            )
            output = connection.send_command("show version")
            connection.disconnect()
        except Exception as e:
            output = f"ERROR connecting: {e}"
            print(output)

    # Store info
    device_data.append({
        "hostname": device["hostname"],
        "IP": device["IP"],
        "info": output.strip()
    })

print("\nInventory Collection Done!\n")

# -----------------------------------------------------------
# SAVE CSV & JSON
# -----------------------------------------------------------
df = pd.DataFrame(device_data)

df.to_csv("network_inventory.csv", index=False)
df.to_json("network_inventory.json", orient="records")

print("✔ CSV Saved: network_inventory.csv")
print("✔ JSON Saved: network_inventory.json")

# -----------------------------------------------------------
# BONUS: MISSING DEVICE DETECTION
# -----------------------------------------------------------
expected_devices = ["Switch1", "Router1", "Firewall1", "AP1"]
found_devices = [d["hostname"] for d in device_data]

missing_devices = [d for d in expected_devices if d not in found_devices]

print("\nChecking for Missing Devices...")
if missing_devices:
    print("⚠ Missing Devices:", missing_devices)
else:
    print("✔ All expected devices found.")

print("\nProject Completed Successfully! ")
