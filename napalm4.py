from my_functions import open_napalm_connection, create_checkpoint
from my_devices import nxos1

# Disable self-signed certificate warnings
import requests
from requests.packages.urllib3.exceptions import InsecureRequestWarning

requests.packages.urllib3.disable_warnings(InsecureRequestWarning)

NXOS_REPLACE_CANDIDATE = "nxos1_replacement_cfg"


if __name__ == "__main__":

    print("\n")
    print("=" * 60)
    print("NX-OS Configuration Replacement Validation")
    print("=" * 60)

    conn = open_napalm_connection(nxos1)

    try:
        print(f"\nConnected to device: {conn.hostname}")

        # Create a rollback checkpoint
        print("\nCreating configuration checkpoint...")
        create_checkpoint(conn)
        print("Checkpoint created successfully.")

        # Stage replacement configuration
        print("\nLoading replacement configuration...")
        print(f"Candidate file: {NXOS_REPLACE_CANDIDATE}")

        conn.load_replace_candidate(
            filename=NXOS_REPLACE_CANDIDATE
        )

        # Display pending changes
        print("\nPending configuration changes:")
        print(">" * 60)

        diff = conn.compare_config()

        if diff:
            print(diff)
        else:
            print("No configuration differences detected.")

        print(">" * 60)

        # Validation only
        print("\nValidation complete.")
        print("Discarding staged configuration.")

        conn.discard_config()

        # Verify candidate was removed
        print("\nChecking for remaining differences...")
        print(">" * 60)

        diff = conn.compare_config()

        if diff:
            print(diff)
        else:
            print("No pending configuration changes.")

        print(">" * 60)

        print("\nConfiguration discard operation successful.")

    except Exception as e:
        print(f"\nOperation failed: {e}")

    finally:
        conn.close()
        print(f"\nConnection to {conn.hostname} closed.")

    print("\n")
    print("=" * 60)
    print("NX-OS Configuration Validation Completed")
    print("=" * 60)
    print("\n")
