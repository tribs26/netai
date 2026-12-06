from concurrent.futures import ThreadPoolExecutor, as_completed
from time import perf_counter

from my_devices1 import network_devices
from my_functions import ssh_command2


def execute_show_version():

    start_time = perf_counter()

    with ThreadPoolExecutor(max_workers=5) as executor:

        futures = [
            executor.submit(ssh_command2, device, "show version")
            for device in network_devices
        ]

        print("\n" + "=" * 70)
        print("DEVICE OUTPUT")
        print("=" * 70)

        for future in as_completed(futures):

            print("\n" + "-" * 70)

            try:
                output = future.result()
                print(output)

            except Exception as e:
                print(f"Task failed: {e}")

            print("-" * 70)

    runtime = perf_counter() - start_time

    print("\n" + "=" * 70)
    print(f"Execution Time: {runtime:.2f} seconds")
    print("=" * 70)


if __name__ == "__main__":
    execute_show_version()
