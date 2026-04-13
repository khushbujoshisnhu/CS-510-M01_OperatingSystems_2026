"""
    Class:   CS-510-10224-M01 Operating Systems Principles 2026
    Author:  Khushbu Joshi
    Date:    04/05/2026

    Description:  This project implements an Operating System Performance and Optimization Simulator
    using Python. The purpose of this application is to analyze and demonstrate key
    operating system functionalities such as disk usage, CPU performance, memory
    management, concurrency (threading), and system error handling.
"""  
import os
import psutil  
import sys
import threading

"""
  Three provided Utility functions to use
"""
def printBlankLines(lines: int):
    for i in range(lines):
        print("")

def printMsg1(num):
    print("Thread 1 cubed: {}" .format(num * num * num))


def printMsg2(num):
    print("Thread 2 squared: {}" .format(num * num))


"""
	This function displays disk usage along with file size and metadata details.
	It retrieves system storage information and shows attributes of a selected file.
"""
def getFileDiskUsageStatistics() -> None:
    print("Getting Disk Statistics")
    file_name = "./projecttwo.txt"

    # Create file if it does not exist
    if not os.path.exists(file_name):
        with open(file_name, "w") as f:
            f.write("Sample file for disk usage statistics.")

    # Disk usage
    disk = psutil.disk_usage('/')
    total_gb = disk.total//(1024**3)
    free_gb = disk.free//(1024**3)

    print("Total Disk Space:", total_gb, "GB")
    print("Free Disk Space:", free_gb, "GB")

    # File stats
    file_stats = os.stat(file_name)
    print("\nFile Information:")
    print("File Name:", file_name)
    print("File Size:", file_stats.st_size, "bytes")
    print("Last Modified:", file_stats.st_mtime)

    printBlankLines(2)

"""
	This function retrieves and displays system memory and virtual memory usage.
	It uses psutil to monitor total, used, and available memory statistics.
"""
def getMemoryStatistics() -> None:
    print("Getting Memory Statistics")

    mem = psutil.virtual_memory()
    swap = psutil.swap_memory()
    print(f"Total Memory: {mem.total/(1024**3):.2f} GB")
    print(f"Used Memory: {mem.used/(1024**3):.2f} GB")
    print(f"Memory Usage: {mem.percent}%")
    print(f"Virtual Memory Used: {swap.used/(1024**3):.2f} GB")

    printBlankLines(2)


"""
	This function retrieves CPU usage statistics and system performance details.
	It also lists running processes using the psutil library.
"""

def getCpuStatistics() -> None:
    print("Getting CPU Statistics")
    
    print(f"CPU Cores: {psutil.cpu_count(logical=True)}")
    print(f"CPU Usage: {psutil.cpu_percent(interval=1)}%")

    print("Running Processes:")
    for proc in psutil.process_iter(['pid', 'name']):
        try:
            print(f"PID: {proc.info['pid']}, Name: {proc.info['name']}")
        except:
            pass

    printBlankLines(2)


"""
	This function demonstrates multithreading by running tasks concurrently.
	It creates and executes multiple threads to show parallel processing.
"""

def showThreadingExample() -> None:
    print("Demonstrating Threading")
   
    t1 = threading.Thread(target=printMsg1, args=(5,))
    t2 = threading.Thread(target=printMsg2, args=(5,))

    print("Starting Threads...")
    t1.start()
    t2.start()

    t1.join()
    t2.join()

    print("Done With Threading!")

    printBlankLines(2)


"""
	This function demonstrates system error handling using exception handling.
	It captures runtime errors and prevents the program from crashing.
"""
def showErrorHandling() -> None:
    print("Demonstrating Error Handling")
    try:       
       res = 10 / 0       
    except ZeroDivisionError:
        print("You can't divide by zero!")        
    except MemoryError:
        print("Memory Error!")        
    else:
        print("Result is", res)        
    finally:
        print("Execution complete.")

    printBlankLines(2)


"""
   Main function, does not require modification.
"""
def main() -> int:
    print("Starting Program")
    print("=============================")
   
    getFileDiskUsageStatistics()   
    
    getCpuStatistics()
    
    getMemoryStatistics()

    showThreadingExample()

    showErrorHandling()


if __name__ == '__main__':
    sys.exit(main())