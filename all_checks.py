import os
import shutil
import sys
import socket


def check_reboot():
    return os.path.exists("reboot required")

def check_disk_full(disk, min_gb, min_percent):
    """Returns True if there isn't enough disk space, False otherwise."""
    du = shutil.disk_usage(disk)
    # Calculate the percentage of free space
    percent_free = 100 * du.free / du.total
    # Calculate how many free gigabytes
    gigabytes_free = du.free / 2**30
    if percent_free < min_percent or gigabytes_free < min_gb:
        return True
    return False

# its a wrapper function
def check_root_full():
    #return true if the root partition is full
    return check_disk_full(disk="/", min_gb=2, min_percent=10)


def check_no_network():
    # Returns true if it fails to resolve Google's URL
    try:
        socket.gethostbyname("www.google.com")
        return False
    except:
        return True

def main(): 
    checks = [
        (check_reboot, "pending reboot"),
        (check_root_full, "root partition full"),
        (check_no_network, "No working network")
    ]
    everything_ok = True
    for check, msg in checks:
        if check(): # if true
            print(msg)
            everything_ok = False
            sys.exit(1)

    if not everything_ok:
        sys.exit(1)
    print("Everything ok")
    sys.exit(0)

main()