from getpass import getpass


username = "admin"
password = getpass()

cisco1 = {
    "hostname": "192.168.37.142",
    "username": "cisco",
    "password": password,
    "platform": "ios",
}

cisco2 = {
    "hostname": "192.168.37.143",
    "username": "cisco",
    "password": password,
    "platform": "ios",
}

arista1 = {
    "hostname": "192.168.37.185",
    "username": "cisco",
    "password": password,
    "platform": "eos",
}

nxos1 = {
    "hostname": "192.168.37.141",
    "username": username,
    "password": password,
    "platform": "nxos",
#    "device_type": "cisco_nxos",
    "optional_args": {"port": 8443},
}

# List of devices
network_devices = [nxos1]
