import requests
import sys
import json
from pprint import pprint

# disable warnings from SSL/TLS certificates
requests.packages.urllib3.disable_warnings()

# use the IP address or hostname of your Cat9300
device = {
   "ip": "192.168.37.143",
   "username": "cisco",
   "password": "cisco",
   "port": "443",
}

module = "ietf-interfaces:interfaces"
url = f"https://{device['ip']}:{device['port']}/restconf/data/{module}"

payload = json.dumps({
  "ietf-interfaces:interface": {
    "name": "Loopback200",
    "description": "Configured by RESTCONF Loopback200",
    "type": "iana-if-type:softwareLoopback",
    "enabled": True,
    "ietf-ip:ipv4": {
      "address": [
        {
          "ip": "172.16.200.1",
          "netmask": "255.255.255.0"
        }
      ]
    }
  }
})
headers = {
  'Content-Type': 'application/yang-data+json',
  'Accept': 'application/yang-data+json',
}

response = requests.post(url, headers=headers, data=json.dumps(payload), auth=(device['username'], device['password']), verify=False)

if (response.status_code == 201):
   print("Successfully added interface")
else:
   print("Issue with adding interface")
