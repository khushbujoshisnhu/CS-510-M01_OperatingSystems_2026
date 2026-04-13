"""
Week 4 Module 4 Assignment
This program retrieves and displays CPU and memory information using the psutil
"""
import psutil

def getcpu_usage():
    """
    Returns the current CPU usage percentage.
    """
    return psutil.cpu_percent(interval=1)

def getcpu_count():
    """
    Returns the number of logical CPUs in the system.
    """
    return psutil.cpu_count(logical=True)

def getmemory_info():
    """
    Returns total memory and memory usage information.
    """
    memory = psutil.virtual_memory()
    total_memory = memory.total
    used_memory = memory.used
    available_memory = memory.available
    memory_percent = memory.percent
    return total_memory, used_memory, available_memory, memory_percent

def main():
    """
    Displays CPU and Memory Information.
    """
    print("System CPU and Memory Information")
    cpu_usage = getcpu_usage()
    cpu_count = getcpu_count()
    print("CPU Information")
    print("CPU Usage Percentage=", cpu_usage)
    print("CPU Count=",cpu_count)
    total_memory,used_memory,available_memory,memory_percent=getmemory_info()
    print("\nMemory Information")
    print("Total Memory= %.3f GB"%(total_memory/(1024**3)))
    print("Used Memory=%.3f GB"%(used_memory/(1024**3)))
    print("Available Memory=%.3f GB"%(available_memory/(1024**3)))
    print("Memory Usage Percentage=%.2f%% "%(memory_percent))

if __name__ == "__main__":
    main()