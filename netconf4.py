from ncclient import manager

with manager.connect(
        host="192.168.37.141",
        port=830,
        username="admin",
        password="cisco",
        hostkey_verify=False,
        device_params={"name":"nexus"}) as m:

    schema = m.get_schema("Cisco-NX-OS-device")

    with open("Cisco-NX-OS-device.yang", "w") as f:
        f.write(schema.data)

    print("Schema saved")
