from my_functions import open_napalm_connection
from my_devices import network_devices


if __name__ == "__main__":

    connections = []

    # Establish connections to all devices
    for device in network_devices:
        conn = open_napalm_connection(device)
        connections.append(conn)

    print("\nStarting configuration deployment process...")
    print("=" * 50)

    for conn in connections:

        print(f"\nConnecting to device: {conn.hostname}")
        print("-" * 50)

        # Load candidate configuration
        config_file = f"{conn.hostname}-loopbacks"

        print(f"Loading configuration file: {config_file}")
        conn.load_merge_candidate(filename=config_file)

        print("\nProposed configuration changes:")
        print(">" * 50)

        diff = conn.compare_config()

        if diff:
            print(diff)
        else:
            print("No configuration changes detected.")

        print(">" * 50)

        # Commit changes if required
        if diff:
            print(f"\nCommitting configuration on {conn.hostname}...")
            conn.commit_config()
            print("Configuration committed successfully.")
        else:
            print(f"\nSkipping commit on {conn.hostname}.")

        print("\nVerifying configuration state after commit...")
        print(">" * 50)

        post_diff = conn.compare_config()

        if post_diff:
            print(post_diff)
        else:
            print("No pending configuration changes.")

        print(">" * 50)

        print(f"Closing connection to {conn.hostname}")
        conn.close()
        print("*" * 80)

    print("\n")
    print("=" * 50)
    print("Configuration deployment completed.")
    print("=" * 50)
    print("\n")
