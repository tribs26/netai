import time
from netmiko import ConnectHandler
from my_devices1 import network_devices


def ssh_command(device, command):
    """
    Establish an SSH connection, execute a command,
    and return the command output.
    """

    connection = ConnectHandler(**device)

    output = connection.send_command(command)

    connection.disconnect()

    return output


def main():
    """
    Collect 'show version' output from all devices sequentially
    and measure execution time.
    """

    start_time = time.time()

    print("\n")
    print("=" * 60)
    print("NETMIKO SERIAL EXECUTION DEMO")
    print("=" * 60)

    for device in network_devices:

        hostname = device["host"]

        print(f"\nConnecting to device: {hostname}")
        print("-" * 60)

        try:
            output = ssh_command(
                device=device,
                command="show version"
            )

            print(output)

            print("-" * 60)
            print(f"Completed collection from {hostname}")

        except Exception as e:
            print(f"Connection failed to {hostname}")
            print(f"Error: {e}")

    end_time = time.time()

    total_time = end_time - start_time

    print("\n")
    print("=" * 60)
    print("EXECUTION SUMMARY")
    print("=" * 60)
    print(f"Total devices processed : {len(network_devices)}")
    print(f"Elapsed time            : {total_time:.2f} seconds")
    print("=" * 60)
    print("\n")


if __name__ == "__main__":
    main()
