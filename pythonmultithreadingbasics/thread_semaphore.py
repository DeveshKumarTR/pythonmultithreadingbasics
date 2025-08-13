import threading
import time

semaphore = threading.Semaphore(2)

def limited_worker(number):
    with semaphore:
        print(f"Thread {number} entering critical section")
        time.sleep(2)
        print(f"Thread {number} leaving critical section")

threads = [threading.Thread(target=limited_worker, args=(i,)) for i in range(5)]
for t in threads:
    t.start()
for t in threads:
    t.join()
print("All threads completed.")
