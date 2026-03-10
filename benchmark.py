import threading
import time
import random
import statistics

def process_record(record_id, results, index):
    processing_time = random.uniform(0.05, 0.15)
    time.sleep(processing_time)
    results[index] = processing_time
    
def run_sequential (num_records):
    results = [0] * num_records
    start = time.time()
    for i in range(num_records):
        process_record(i, results, i)
    end = time.time()
    return end - start, results

def run_multithreaded(num_records, num_threads):
    results = [0] * num_records
    threads = []
    start = time.time()
    for i in range (num_records):
        t = threading.Thread(target=process_record, args = (i, results, i))
        threads.append(t)
        t.start()
        if len (threads ) >= num_threads:
            for t in threads:
                t.join()
            threads = []
        for t in threads:
            t.join()
        end = time.time()
        return end - start, results
            
    
def print_report(num_records, seq_time, mt_time, seq_results):
    print("=" * 55)
    print("   DATA PROCESSING PIPELINE - BENCHMARK REPORT")
    print("=" * 55)
    print(f"  Records Processed     : {num_records}")
    print(f"  Avg Latency           : {statistics.mean(seq_results)*1000:.1f} ms")
    print("-" * 55)
    print(f"  Sequential Time       : {seq_time:.3f} seconds")
    print(f"  Multi-Threaded Time   : {mt_time:.3f} seconds")
    print(f"  Speedup               : {seq_time/mt_time:.2f}x faster")
    print(f"  Throughput (seq)      : {num_records/seq_time:.1f} records/sec")
    print(f"  Throughput (threaded) : {num_records/mt_time:.1f} records/sec")
    print("=" * 55)


if __name__ == "__main__":
    NUM_RECORDS = 20
    NUM_THREADS = 5

    print(f"\nProcessing {NUM_RECORDS} records sequentially...")
    seq_time, seq_results = run_sequential(NUM_RECORDS)

    print(f"Processing {NUM_RECORDS} records with {NUM_THREADS} threads...")
    mt_time, mt_results = run_multithreaded(NUM_RECORDS, NUM_THREADS)

    print_report(NUM_RECORDS, seq_time, mt_time, seq_results)
