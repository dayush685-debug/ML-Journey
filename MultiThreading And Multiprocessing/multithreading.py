### Multithreading
## When to use Multi Threading

import threading
import time

def print_numbers():
    for i in range(5):
        print(f"Number: {i}")

def print_letter():
    for letter in "abcde":
        print(f"Letter: {letter}")

##create 2 threads
t1=threading.Thread(target=print_numbers)
t2=threading.Thread(target=print_letter)

t = time.time()
t1.start()
t2.start()

### Wait for the threads to join
t1.join()
t2.join()

finished_time = time.time() - t
print(finished_time)    