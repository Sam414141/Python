import threading
import time

def task(name, seconds):
    print(f"{name} started (will take {seconds}s)")
    time.sleep(seconds)
    print(f"{name} finished!")

# 1. Create both threads

print("Programm is Started.........")
print("Planning for the 2 threads.........")

t1 = threading.Thread(target=task, args=("Thread 1", 4))
t2 = threading.Thread(target=task, args=("Thread 2", 2))
t1.start()
t2.start()

print("11111111111111111111")
# 3. Wait for BOTH threads to finish before moving on

t1.join()
t2.join()

print("Both threads are done! Moving on...")
