import random
import uuid
import json
from typing import Iterator

def generate_batch(n: int) -> Iterator[dict]:
    """
    Generates n unique property records using only standard library.
    Each record is approx 2.5KB in size.
    """
    # Pre-generate some large text to simulate address/description padding
    padding = "X" * 2400

    for _ in range(n):
        yield {
            "id": uuid.uuid4(),
            "price": random.uniform(50000.0, 5000000.0),
            "surface_total": random.randint(50, 1000),
            "surface_covered": random.randint(40, 900),
            "location_lat": random.uniform(-90.0, 90.0),
            "location_lon": random.uniform(-180.0, 180.0),
            "address_raw": f"Generated Address {random.randint(1, 10000)} {padding}"
        }
