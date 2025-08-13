import threading
import time

# Example of a race condition
shared_counter = 0

def increment():
    global shared_counter
    for _ in range(10000):
        shared_counter += 1

threads = [threading.Thread(target=increment) for _ in range(5)]
for t in threads:
    t.start()
for t in threads:
    t.join()
print(f"Race condition result: {shared_counter}")

# Example of deadlock
lock1 = threading.Lock()
lock2 = threading.Lock()

def deadlock_worker():
    with lock1:
        time.sleep(0.1)
        with lock2:
            print("Acquired both locks")

# Uncomment to see deadlock (will hang)
# t1 = threading.Thread(target=deadlock_worker)
# t2 = threading.Thread(target=deadlock_worker)
# t1.start()
# t2.start()
# t1.join()
# t2.join()
