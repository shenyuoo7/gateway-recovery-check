# OpenWrt One gateway evidence triage

This host tool takes a read-only IPv4 evidence snapshot and reports the first proven failure from WAN carrier, netifd interface state, address availability and gateway/upstream probes. See [the OpenWrt One network defaults](https://github.com/openwrt/openwrt/blob/20ce29310bc9354c93caab8e72dfffcb6fcdc2e8/target/linux/mediatek/filogic/base-files/etc/board.d/02_network) and [the board DTS](https://github.com/openwrt/openwrt/blob/20ce29310bc9354c93caab8e72dfffcb6fcdc2e8/target/linux/mediatek/dts/mt7981b-openwrt-one.dts). The baseline's default physical WAN is eth0 and LAN is eth1.

The first two JSON objects are the response bodies from `ubus call system board` and `ubus call network.interface.wan status`. The `carrier.eth0` value represents `/sys/class/net/eth0/carrier`. The `probe` object holds separately observed gateway and upstream reachability. The synthetic demo reaches the gateway and fails the upstream probe. The report covers the stock IPv4 layout and does not change router settings or infer an exact route/ISP fault.

## Replay

```text
python -B gateway_triage.py demo.json
```

## Regression checks

```text
python -B -m unittest discover -s . -v
```

Requires Python 3.10 or newer and its standard library. Run from the repository root. Exit codes are 0 for accepted evidence, 1 for a reported issue, and 2 for invalid or incomplete input.
