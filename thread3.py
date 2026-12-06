from concurrent.futures import ProcessPoolExecutor, as_completed
import time
from my_devices1 import network_devices
from my_functions import ssh_command2


def main():
    """
    Execute 'show version' concurrently using multiple processes.
    Display the output from each device and measure execution time.
    """

    print("=" * 60)
    print("PROCESSPOOL EXECUTOR DEMO")
    print("=" * 60)

    start_time = time.time()
    worker_count = 5

    with ProcessPoolExecutor(max_workers=worker_count) as executor:

        futures = [
            executor.submit(
                ssh_command2,
                device,
                "show version"
            )
            for device in network_devices
        ]

        for future in as_completed(futures):
            print("\n" + "=" * 60)

            try:
                result = future.result()
                print(result)
            except Exception as error:
                print(f"Task failed: {error}")

            print("=" * 60)

    elapsed_time = time.time() - start_time

    print("\n")
    print(f"Execution completed in {elapsed_time:.2f} seconds")
    print("\n")


if __name__ == "__main__":
    main()
