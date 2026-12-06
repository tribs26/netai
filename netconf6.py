from ncclient import manager

loopback_cfg = """
<config>
  <System xmlns="http://cisco.com/ns/yang/cisco-nx-os-device">
    <intf-items>
      <lb-items>
        <LbRtdIf-list>
          <id>lo100</id>
          <adminSt>up</adminSt>
        </LbRtdIf-list>
      </lb-items>
    </intf-items>
    <ipv4-items>
      <inst-items>
        <dom-items>
          <Dom-list>
            <name>default</name>
            <if-items>
              <If-list>
                <id>lo100</id>
                <addr-items>
                  <Addr-list>
                    <addr>10.100.100.1/32</addr>
                  </Addr-list>
                </addr-items>
              </If-list>
            </if-items>
          </Dom-list>
        </dom-items>
      </inst-items>
    </ipv4-items>
  </System>
</config>
"""

with manager.connect(
        host="192.168.37.141",
        port=830,
        username="admin",
        password="cisco",
        hostkey_verify=False,
        device_params={"name": "nexus"}) as m:

    result = m.edit_config(
        target="running",
        config=loopback_cfg
    )

    print(result.xml)
