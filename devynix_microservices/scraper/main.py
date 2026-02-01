import time
import requests
import random
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

API_URL = "http://api:8000"
TOTAL_RECORDS = 10000

def wait_for_api():
    logger.info("Waiting for API to be ready...")
    while True:
        try:
            response = requests.get(f"{API_URL}/health", timeout=2)
            if response.status_code == 200:
                logger.info("API is ready!")
                return
        except requests.exceptions.RequestException:
            pass
        time.sleep(2)

def generate_record():
    return {
        "price": round(random.uniform(100000, 1000000), 2),
        "surface": round(random.uniform(20, 200), 2),
        "location": random.choice(["New York", "London", "Paris", "Tokyo", "Berlin"])
    }

def run_scraper():
    wait_for_api()

    logger.info(f"Starting batch of {TOTAL_RECORDS} records...")
    start_time = time.time()
    
    success_count = 0
    error_count = 0

    for i in range(TOTAL_RECORDS):
        record = generate_record()
        try:
            resp = requests.post(f"{API_URL}/ingest", json=record)
            if resp.status_code == 200:
                success_count += 1
            else:
                error_count += 1
                logger.error(f"Error {resp.status_code}: {resp.text}")
        except Exception as e:
            error_count += 1
            logger.error(f"Request failed: {e}")
        
        if (i + 1) % 1000 == 0:
            logger.info(f"Processed {i + 1} records...")

    end_time = time.time()
    duration = end_time - start_time
    
    logger.info(f"Batch finished in {duration:.2f} seconds.")
    logger.info(f"Success: {success_count}, Errors: {error_count}")
    logger.info(f"Average throughput: {TOTAL_RECORDS / duration:.2f} req/s")

if __name__ == "__main__":
    run_scraper()
