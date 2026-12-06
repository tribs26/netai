from getpass import getpass

username = "admin"
password = getpass()

nxos1 = {
    "host": "192.168.37.141",
    "username": username,
    "password": password,
    "device_type": "cisco_nxos",
}

cisco1 = {
    "host": "192.168.37.142",
    "username": "cisco",
    "password": password,
    "device_type": "cisco_ios",
    "disabled_algorithms": {
        "keys": ["rsa-sha2-256", "rsa-sha2-512"]
    },
}

cisco2 = {
    "host": "192.168.37.143",
    "username": "cisco",
    "password": password,
    "device_type": "cisco_ios",
    "disabled_algorithms": {
        "keys": ["rsa-sha2-256", "rsa-sha2-512"]
    },
}

network_devices = [
    nxos1,
    cisco1,
    cisco2,
]
