from napalm import get_network_driver
from netmiko import ConnectHandler

def open_napalm_connection(device):
    device = device.copy()
    platform = device.pop("platform")
    driver = get_network_driver(platform)
    conn = driver(**device)
    conn.open()
    return conn


def create_backup(conn):
    backup = conn.get_config()
    filename = f"{conn.hostname}-running.txt"
    with open(filename, "w") as f:
        f.write(backup["running"])


def ssh_command(device, command):
    """Establish an SSH connection. Execute show command, return results."""
    device = ConnectHandler(**device)
    output = device.send_command(command)
    device.disconnect()
    print("\n")
    print("-" * 20)
    print(output)
    print("-" * 20)
    print("\n")
    return


def ssh_command2(device, command):
    """Establish an SSH connection. Execute show command, return results."""
    device = ConnectHandler(**device)
    output = device.send_command(command)
    device.disconnect()
    return output

def create_checkpoint(conn):
    if "nxos" in conn.platform:
        filename = f"{conn.hostname}-checkpoint.txt"
        backup = conn._get_checkpoint_file()
        with open(filename, "w") as f:
            f.write(backup)
    else:
        raise ValueError("Checkpoint requires NX-OS")
