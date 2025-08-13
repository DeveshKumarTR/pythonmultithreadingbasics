import threading
import time

lock = threading.Lock()

shared_resource = 0

def safe_increment():
    global shared_resource
    for _ in range(10000):
        with lock:
            shared_resource += 1

threads = [threading.Thread(target=safe_increment) for _ in range(5)]
for t in threads:
    t.start()
for t in threads:
    t.join()
print(f"Final value: {shared_resource}")
