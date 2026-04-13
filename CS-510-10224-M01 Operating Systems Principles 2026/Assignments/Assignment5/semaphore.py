'''
Demonstration of process synchronization using Semaphore
'''
import threading
import time
import random

# initialize semaphore with 3 
# so 3-threads can access the resource at the same time
semaphore = threading.Semaphore(3)
def use_resource(thread_id):
    print("Thread {} is waiting to access the resource".format(thread_id))
    semaphore.acquire()
    print("Thread {} entered the critical section".format(thread_id))
    time.sleep(random.randint(1,3))
    print("Thread {} leaving the critical section".format(thread_id))
    semaphore.release()

def main():
    threads = []
    # create 10 threads
    for i in range(1,11):
        t = threading.Thread(target=use_resource, args=(i,))
        threads.append(t)
        t.start()
    for t in threads:
        t.join()
    print("\nProgram finished successfully")

if __name__ == "__main__":
    main()