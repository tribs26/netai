from pprint import pprint
from my_devices import network_devices
from my_functions import open_napalm_connection, create_backup


if __name__ == "__main__":

    connections = []

    # Open connections to all devices
    for device in network_devices:
        conn = open_napalm_connection(device)
        connections.append(conn)

    # Print ARP Tables
    print("\n" * 2)
    print("Print ARP Table of All Devices")
    print("-" * 30)

    for conn in connections:
        print(f"\nDevice Platform: {conn.platform}")
        print("-" * 10)

        try:
            pprint(conn.get_arp_table())
        except Exception as e:
            print(f"Failed to retrieve ARP table: {e}")

        print("-" * 10)

    # Print NTP Peers
    print("\n" * 2)
    print("Print NTP Peers If Available")
    print("-" * 30)

    for conn in connections:
        print(f"\nDevice Platform: {conn.platform}")
        print("-" * 10)

        try:
            pprint(conn.get_ntp_peers())

        except NotImplementedError:
            print(
                f"NTP Peers getter not implemented for device type "
                f"{conn.platform}"
            )

        except Exception as e:
            print(f"Failed to retrieve NTP peers: {e}")

        print("-" * 10)

    # Create Backups
    print("\n" * 2)
    print("Capture and Write Backups to Disk")
    print("-" * 30)

    for conn in connections:
        print(f"Creating backup for {conn.hostname}...")

        try:
            create_backup(conn)
            print("Backup completed successfully.")

        except Exception as e:
            print(f"Backup failed: {e}")

        finally:
            conn.close()

    print("\nAll operations completed.\n")
