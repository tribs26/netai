from ncclient import manager
from pprint import pprint

with manager.connect(
        host="192.168.37.141",
        port=830,
        username="admin",
        password="cisco",
        hostkey_verify=False,
        device_params={"name": "nexus"},
        timeout=30) as m:

    print("Connected")

    pprint(m.server_capabilities)
