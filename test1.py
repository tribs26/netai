from netmiko import ConnectHandler
from my_devices1 import cisco1

net_connect = ConnectHandler(**cisco1)

print(
    net_connect.send_command(
        "show ip int brief"
    )
)

net_connect.disconnect()
