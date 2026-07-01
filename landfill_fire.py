import numpy as np
import pandas as pd

# CONSTANTS FROM YOUR INVESTIGATION
TOTAL_ACREAGE = 200
COAL_PERCENT_IN_COVER = 0.12  # 12% combustible fuel matrix
#NEW DATA ORIGIN: 3D Field Logs (Borehole ID, Reading Depth, and Temperature)
field_readings = {
    "Borehole_ID": [
        "BH-01",
        "BH-01",
        "BH-01",
        "BH-02",
        "BH-02",
        "BH-02",
        "BH-03",
        "BH-03",
        "BH-03",
    ],
    "Sensor_Depth_Ft": [
        10,
        25,
        40,
        10,
        25,
        40,
        10,
        25,
        40,
    ],  # Vertically profiling the hole
    "Temperature_F": [
        95.2,
        185.4,
        110.1,  # BH-01 peaks at 25
         85.0,
        92.3,
        98.2,  # BH-02 is relatively cool
        120.5,
        245.3,
        210.1,  # BH-03 is dangerously hot deep down
    ],
}

# 2. CREATE THE DATAFRAME
df = pd.DataFrame(field_readings)

# 3. DATA SCIENCE FILTERING: Isolate Critical Fire Zones (> 150°F)
# 2. CREATE THE DATAFRAME
df = pd.DataFrame(field_readings)

# 3. DATA SCIENCE FILTERING: Isolate Critical Fire Zones (> 150°F)
# This identifies exactly where your irrigation piping needs to target vertically.
critical_hotspots = df[df["Temperature_F"] > 150]

print("\n=== 1. CRITICAL VERTICAL HOTSPOTS FOR IRRIGATION PIPING ===")
print(critical_hotspots)

# 4. PANDAS AGGREGATION: Find the absolute hottest vertical layer across the landfill
vertical_profile = df.groupby("Sensor_Depth_Ft")["Temperature_F"].mean()
print("\n=== 2. AVERAGE TEMPERATURE BY VERTICAL DEPTH LAYER ===")
print(vertical_profile)
# 5. SORTING DATA: Show the absolute hottest sensor readings first
sorted_hotspots = df.sort_values(by="Temperature_F", ascending=False)

print("\n=== 3. ALL READINGS SORTED BY TEMPERATURE (HOTTEST FIRST) ===")
print(sorted_hotspots)
