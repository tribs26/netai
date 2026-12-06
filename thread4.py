from concurrent.futures import ProcessPoolExecutor
import time

from my_devices1 import network_devices
from my_functions import ssh_command2


def gather_device_info(device):
    """Collect multiple commands from a Cisco device."""

    output = []

    commands = [
        "show version",
        "show ip interface brief",
        "show ip arp"
    ]

    for command in commands:
        output.append(f"\n{'=' * 60}")
        output.append(f"Device: {device['host']}")
        output.append(f"Command: {command}")
        output.append(f"{'=' * 60}\n")
        output.append(ssh_command2(device, command))

    return "\n".join(output)


def main():

    start_time = time.time()

    print("=" * 60)
    print("CISCO DEVICE INFORMATION GATHERING")
    print("=" * 60)

    max_procs = 5

    with ProcessPoolExecutor(max_workers=max_procs) as pool:

        results = pool.map(
            gather_device_info,
            network_devices
        )

        for result in results:
            print("\n" + "-" * 80)
            print(result)
            print("-" * 80)

    elapsed_time = time.time() - start_time

    print(f"\nFinished in {elapsed_time:.2f} seconds\n")


if __name__ == "__main__":
    main()
