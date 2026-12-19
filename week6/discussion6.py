# ==========================================
# Question 1: Managing Shipment Information (Dictionary)
# ==========================================
# Create a dictionary to store shipment IDs and their statuses.
# Each shipment ID should be a key and its status should be a value.

# 1. Create a dictionary.
# 2. Retrieve the status of a specific shipment (SHP103).
# 3. Print the shipment ID and its current status.

shipments = {
    "SHP101": "Delivered",
    "SHP102": "In Transit",
    "SHP103": "Pending",
    "SHP104": "Delivered",
    "SHP105": "In Transit"
}

shipment_id = "SHP103"

status = shipments[shipment_id]

print(f"Shipment ID: {shipment_id}")
print(f"status: {status}")


# ==========================================
# Question 2: Managing Shipments Using Dictionary Methods
# ==========================================

# Use dictionary methods to manage shipment records.

# 1. Update the status of SHP103 to "In Transit".
# 2. Add a new shipment (SHP106) with status "Pending".
# 3. Remove a completed shipment (SHP101).
# 4. Display all shipment IDs using keys().
# 5. Display all shipment statuses using values().
# 6. Display all shipment IDs and statuses using items().

shipments["SHP103"] = "In Transit" # Update

shipments["SHP106"] = "Pending" # Add

shipments.pop("SHP101") # Remove 


print("\nShipments Keys")
for key in shipments.keys(): 
  print(key)

print("\nShipments Values")
for value in shipments.values(): 
  print(value)


print("\nShipments Keys & Values")
for key, value in shipments.items(): 
  print(f"{key}: {value}")


# ==========================================
# Question 3: Managing Delivery Cities (Sets)
# ==========================================

# Create two sets representing delivery regions.

# 1. Create a set for the North region.
# 2. Create a set for the South region.
# 3. Use Union to find all unique delivery cities.
# 4. Use Intersection to find cities served by both regions.
# 5. Use Difference to find cities unique to each region.

north = {"New York", "Dallas", "Miami"}

south = {"Miami", "Atlanta", "Dallas"}

print(north | south) # north.union(south)

print(north & south)

north_only = north - south 

print(north_only)

south_only = south - north

print(south_only)
