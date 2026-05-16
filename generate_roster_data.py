import csv
import json
import random
from datetime import datetime, timedelta


def generate_roster_data():
    # 1. Drivers JSON (Nested data & Missing Vehicles)
    drivers = []
    for i in range(1, 51):  # DRV_1 to DRV_50
        has_vehicle = random.random() > 0.1  # ~10% of drivers are unassigned
        drivers.append(
            {
                "driver_id": f"DRV_{i}",
                "full_name": f"Driver {i}",
                "status": random.choice(["ACTIVE", "ACTIVE", "SUSPENDED"]),
                "vehicle_id": (
                    f"VEH_{random.randint(100, 140)}" if has_vehicle else None
                ),
                "contact_info": {
                    "email": f"driver{i}@globalfleet.com",
                    "phone": f"555-01{i:02d}",
                },
            }
        )

    with open("data/raw_fleet/drivers.json", "w") as f:
        for d in drivers:
            f.write(json.dumps(d) + "\n")

    # 2. Vehicles CSV (Contains Duplicates!)
    with open("data/raw_fleet/vehicles.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(
            ["vehicle_id", "make", "model", "year", "last_maintenance_date"]
        )

        for i in range(100, 145):
            vid = f"VEH_{i}"
            make = random.choice(["Ford", "Mercedes", "Freightliner"])
            model = (
                "Transit"
                if make == "Ford"
                else "Sprinter" if make == "Mercedes" else "Cascadia"
            )
            year = random.randint(2015, 2023)

            # Write original record
            date1 = datetime.now() - timedelta(days=random.randint(30, 300))
            writer.writerow([vid, make, model, year, date1.strftime("%Y-%m-%d")])

            # Introduce duplicates for ~30% of vehicles (a newer maintenance date)
            if random.random() > 0.7:
                date2 = date1 + timedelta(days=random.randint(5, 20))
                writer.writerow([vid, make, model, year, date2.strftime("%Y-%m-%d")])

    print("✅ Generated drivers.json and vehicles.csv in data/raw_fleet/")


if __name__ == "__main__":
    generate_roster_data()
