from concurrent.futures import ThreadPoolExecutor, wait
from time import perf_counter

from my_devices1 import network_devices
from my_functions import ssh_command2


def execute_show_version():
    """
    Run 'show version' on all devices concurrently using
    ThreadPoolExecutor and display the collected output.
    """

    start = perf_counter()
    thread_count = 5

    with ThreadPoolExecutor(max_workers=thread_count) as executor:

        task_list = [
            executor.submit(ssh_command2, device, "show version")
            for device in network_devices
        ]

        wait(task_list)

    print("\n" + "=" * 70)
    print("DEVICE OUTPUT")
    print("=" * 70)

    for index, task in enumerate(task_list, start=1):
        print(f"\nDevice #{index}")
        print("-" * 70)
        print(task.result())
        print("-" * 70)

    runtime = perf_counter() - start

    print("\n" + "=" * 70)
    print(f"Execution Time: {runtime:.2f} seconds")
    print("=" * 70 + "\n")


if __name__ == "__main__":
    execute_show_version()
