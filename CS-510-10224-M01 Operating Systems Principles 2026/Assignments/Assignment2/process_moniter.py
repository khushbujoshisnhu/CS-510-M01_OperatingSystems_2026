"""
Process Monitor Program
CS 510 - Module Two Activity
This program displays running system processes using psutil.
"""

import psutil

def display_processes():
    """
    Extracts all currently running system processes using psutil and displays
    1) Process ID (PID)
    2) Process Name
    3) Memory usage percentage
    4) CPU usage percentage in table format
    """
    print("=" * 80)
    print("{:<10} {:<30} {:<12} {:<10}".format("PID", "Process Name", "Memory %", "CPU %"))
    print("=" * 80)

    # Loop through running processes and display details
    for process in psutil.process_iter():
        try:
            pid = process.pid
            name = process.name()
            memory = process.memory_percent()
            cpu = process.cpu_percent(0.1)
            print("{:<10} {:<30} {:<12.2f} {:<10.2f}".format(pid, name, memory, cpu))
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            continue

display_processes()
