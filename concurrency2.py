import time
import threading

from my_devices1 import network_devices
from my_functions import ssh_command


def main():
    """
    Execute 'show version' on multiple devices using
    Python threads and measure the total execution time.
    """

    start_time = time.time()

    print("\n")
    print("=" * 60)
    print("NETMIKO CONCURRENT EXECUTION USING THREADS")
    print("=" * 60)

    threads = []

    # Create and start threads
    for device in network_devices:

        hostname = device.get("host", device.get("hostname"))

        print(f"Creating thread for device: {hostname}")

        thread = threading.Thread(
            target=ssh_command,
            args=(device, "show version"),
            name=f"Thread-{hostname}",
        )

        threads.append(thread)

        thread.start()

        print(f"Started thread: {thread.name}")

    print("\nWaiting for all threads to complete...\n")

    # Wait for all threads
    for thread in threads:

        thread.join()

        print(f"Completed: {thread.name}")

    end_time = time.time()

    total_time = end_time - start_time

    print("\n")
    print("=" * 60)
    print("EXECUTION SUMMARY")
    print("=" * 60)
    print(f"Total devices processed : {len(network_devices)}")
    print(f"Total threads created   : {len(threads)}")
    print(f"Execution time          : {total_time:.2f} seconds")
    print("=" * 60)
    print("\n")


if __name__ == "__main__":
    main()
