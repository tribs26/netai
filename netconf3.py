from ncclient import manager

filter_xml = """
<System xmlns="http://cisco.com/ns/yang/cisco-nx-os-device"/>
"""

with manager.connect(
        host="192.168.37.141",
        port=830,
        username="admin",
        password="cisco",
        hostkey_verify=False,
        device_params={"name": "nexus"}) as m:

    result = m.get_config(
        source="running",
        filter=("subtree", filter_xml)
    )

    print(result.xml)
