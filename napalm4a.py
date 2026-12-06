from my_functions import open_napalm_connection, create_checkpoint
from my_devices import nxos1

# Disable Self-signed Certificate Warnings
import requests
from requests.packages.urllib3.exceptions import InsecureRequestWarning

requests.packages.urllib3.disable_warnings(InsecureRequestWarning)

NXOS_REPLACE_CANDIDATE = "nxos1_replacement_cfg"


if __name__ == "__main__":

    conn = open_napalm_connection(nxos1)

    try:
        # Create checkpoint
        create_checkpoint(conn)

        print("\n")
        print("=" * 60)
        print(f"Connected to {conn.hostname}")
        print("=" * 60)

        # Stage replacement configuration
        conn.load_replace_candidate(
            filename=NXOS_REPLACE_CANDIDATE
        )

        print("\nReplacement configuration loaded")
        print(f"Candidate file: {NXOS_REPLACE_CANDIDATE}")

        # NXOS rollback-patch often fails here
        print("\nAttempting configuration comparison")

        try:
            print(">" * 60)

            diff = conn.compare_config()

            if diff:
                print(diff)
            else:
                print("No differences detected")

            print(">" * 60)

        except Exception as e:
            print(
                f"compare_config() failed on NX-OS: {e}"
            )
            print(
                "Candidate configuration was uploaded successfully."
            )

        print("\nDiscarding candidate configuration...")
        conn.discard_config()

        print("Candidate configuration discarded.")

    except Exception as e:
        print(f"\nOperation failed: {e}")

    finally:
        conn.close()
        print(f"\nConnection to {conn.hostname} closed")
