import time
import timeit
from sqlalchemy.exc import OperationalError
from generator import generate_batch
from processor import process_record
from storage import get_engine, init_db, batch_save

def wait_for_db(engine, max_retries=30, delay=1):
    """Wait for database to be ready."""
    print("Waiting for database...")
    for i in range(max_retries):
        try:
            with engine.connect() as conn:
                return
        except OperationalError:
            print(f"Database not ready. Retrying {i+1}/{max_retries}...")
            time.sleep(delay)
    raise Exception("Database could not be reached.")

def run_pipeline():
    NUM_RECORDS = 10000
    BATCH_SIZE = 1000

    engine = get_engine()
    wait_for_db(engine)
    init_db(engine)

    print(f"Starting pipeline using SINGLE process to ingest {NUM_RECORDS} records...")

    start_time = time.perf_counter()

    # Generator returns an iterator, we process in chunks
    records_buffer = []
    
    # Generate all at once? Or stream? The prompt implies 10k items.
    # Streaming is more memory efficient but splitting into batches for DB insert is key.
    
    gen_iter = generate_batch(NUM_RECORDS)
    
    count_valid = 0
    count_total = 0

    for raw_record in gen_iter:
        processed_record = process_record(raw_record)
        if processed_record:
            records_buffer.append(processed_record)
            count_valid += 1
        
        count_total += 1
        
        if len(records_buffer) >= BATCH_SIZE:
            batch_save(records_buffer, engine)
            records_buffer = []

    # Insert remaining
    if records_buffer:
        batch_save(records_buffer, engine)

    end_time = time.perf_counter()
    total_time = end_time - start_time


if __name__ == "__main__":
    run_pipeline()
