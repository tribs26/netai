from napalm import get_network_driver
from pprint import pprint
from my_devices import network_devices

def napalm_connection(device):
    device = device.copy()
    platform = device.pop("platform")
    driver = get_network_driver(platform)
    conn = driver(**device)
    conn.open()
    return conn

if __name__ == "__main__":
    connections = []
    for device in network_devices:
        conn = napalm_connection(device)
        connections.append(conn)

print()
print("\n")
print("print facts for my devices")
print("=" * 30)
for conn in connections:
    print()
    print("=" * 10)
    pprint("{} facts:".format(conn.platform))
    pprint(conn.get_facts())
    print("=" * 10)
    conn.close()
print()
print("\n")
