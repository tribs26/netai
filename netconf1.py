from device_info import ios_xe1
from ncclient import manager

with manager.connect(
    host=ios_xe1["host"],
    port=ios_xe1["port"],
    username=ios_xe1["username"],
    password=ios_xe1["password"],
    hostkey_verify=False
) as m:

    print("\nNETCONF Capabilities\n")

    for capability in m.server_capabilities:
        print(capability)
