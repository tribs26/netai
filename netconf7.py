from ncclient import manager
import xml.dom.minidom

# Example: Pull just the VLAN (bd-items) section
xml_filter = """
<filter type="subtree">
  <System xmlns="http://cisco.com">
    <bd-items/>
  </System>
</filter>
"""

with manager.connect(
        host="192.168.37.141",
        port=830,
        username="admin",
        password="cisco",
        hostkey_verify=False,
        device_params={"name": "nexus"}) as m:

    response = m.get_config(source="running", filter=xml_filter)
    # Pretty-print the XML so it is easy to read
    pretty_xml = xml.dom.minidom.parseString(response.xml).toprettyxml(indent="  ")
    print(pretty_xml)

