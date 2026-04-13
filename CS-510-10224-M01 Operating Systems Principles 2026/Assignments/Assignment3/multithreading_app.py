# CS 510 Module Understanding how operating systems handle multi-threading 

# CS-510 Week 3 Module 3

import threading
import time

def print_numbers():
    """
    Prints numbers from 1 to 5 with 1 second delay
    """
    for i in range(1, 6):
        print("{} = Number: {}".format(threading.current_thread().name,i))
        time.sleep(0.5)

def print_letters():
    """
    Prints letters from A to E with 1 second delay
    """
    for letter in ['A', 'B', 'C', 'D', 'E']:
        print("{} = Letter: {}".format(threading.current_thread().name,letter))
        time.sleep(0.5)

def main():

    # Create threads with names
    thread1 = threading.Thread(target=print_numbers, name="Numbers Thread")
    thread2 = threading.Thread(target=print_letters, name="Letters Thread")
    print("Starting threads...\n")
    thread1.start()
    thread2.start()
    # Wait for threads to finish
    thread1.join()
    thread2.join()
    
if __name__ == "__main__":
    main()