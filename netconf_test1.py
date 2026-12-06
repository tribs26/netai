from device_info import ios_xe1
from ncclient import manager
import os

os.makedirs("ios_xe_yang", exist_ok=True)

# List of models you want to pull from the router
models = [
    "ietf-interfaces",
    "ietf-ip",
    "ietf-yang-types",
    "ietf-inet-types",
    "iana-if-type",
    "Cisco-IOS-XE-native",
    "Cisco-IOS-XE-interfaces",
    "Cisco-IOS-XE-types",
    "Cisco-IOS-XE-features",
]

with manager.connect(host=ios_xe1["host"], port=ios_xe1["port"],
                     username=ios_xe1["username"],
                     password=ios_xe1["password"],
                     hostkey_verify=False) as m:

    for model in models:
        try:
            schema = m.get_schema(model)
            with open(f"ios_xe_yang/{model}.yang", "w") as f:
                f.write(schema.data)
            print(f"Downloaded: {model}.yang")
        except Exception as e:
            print(f"Failed {model}: {e}")
