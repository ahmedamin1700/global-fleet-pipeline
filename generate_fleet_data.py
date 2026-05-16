import csv
import random
import json
import uuid
from datetime import datetime, timedelta


def generate_messy_data(filename="data/raw_fleet/messy_deliveries.csv", num_rows=50000):
    drivers = [f"DRV_{i}" for i in range(1, 51)]

    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(
            [
                "delivery_id",
                "driver_id",
                "delivery_timestamp",
                "revenue_string",
                "telemetry_json",
            ]
        )

        for _ in range(num_rows):
            # 1. Randomly drop some delivery IDs (Bad Data!)
            del_id = str(uuid.uuid4()) if random.random() > 0.05 else None

            # 2. Mix up timestamp formats (Bad Data!)
            base_time = datetime.now() - timedelta(days=random.randint(0, 30))
            if random.random() > 0.5:
                ts = base_time.strftime("%Y-%m-%d %H:%M:%S")  # Standard
            else:
                ts = base_time.strftime("%d/%m/%Y")  # European Date only

            # 3. Messy strings for money (Bad Data!)
            rev = round(random.uniform(10.0, 500.0), 2)
            if random.random() > 0.5:
                rev_str = f"${rev}"
            else:
                rev_str = f"{rev} USD"

            # 4. Nested JSON data inside the CSV (Complex Data!)
            telemetry = json.dumps(
                {
                    "temperature_celsius": round(random.uniform(18.0, 25.0), 1),
                    "mileage_driven": round(random.uniform(5.0, 150.0), 1),
                }
            )

            writer.writerow([del_id, random.choice(drivers), ts, rev_str, telemetry])

    print(f"✅ Generated {num_rows} messy rows at {filename}")


if __name__ == "__main__":
    generate_messy_data()
