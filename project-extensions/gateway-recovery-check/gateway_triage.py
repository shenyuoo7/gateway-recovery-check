"""Classify an OpenWrt One IPv4 outage from a read-only evidence snapshot."""
import argparse
from ipaddress import IPv4Address
import json
from pathlib import Path
import sys


def classify(snapshot):
    board = snapshot["system_board"]["board_name"]
    if board != "openwrt,one":
        raise ValueError(f"expected openwrt,one board_name, got {board!r}")
    wan = snapshot["wan_status"]
    device = "eth0"  # OpenWrt One default physical WAN from filogic board.d/02_network.
    carrier = snapshot["carrier"].get(device)
    if type(carrier) is not int or carrier not in (0, 1):
        raise ValueError(f"missing or invalid carrier evidence for {device}")
    wan_up = wan["up"]
    if type(wan_up) is not bool:
        raise ValueError("WAN up field must be true or false")
    addresses = [str(IPv4Address(entry["address"])) for entry in wan.get("ipv4-address", [])]
    if not carrier:
        diagnosis = "no_carrier"
    elif not wan_up:
        diagnosis = "wan_not_up"
    elif not addresses:
        diagnosis = "no_ipv4_address"
    else:
        probe = snapshot["probe"]
        if type(probe["gateway"]) is not bool or type(probe["upstream"]) is not bool:
            raise ValueError("gateway and upstream probe fields must be booleans")
        if not probe["gateway"]:
            diagnosis = "gateway_probe_failed"
        elif not probe["upstream"]:
            diagnosis = "upstream_probe_failed"
        else:
            diagnosis = "reachable"
    return {"board": board, "device": device, "carrier": carrier, "wan_up": wan_up,
            "wan_logical_device": wan.get("l3_device"),
            "ipv4_addresses": addresses, "diagnosis": diagnosis}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    args = parser.parse_args()
    try:
        report = classify(json.loads(args.snapshot.read_text(encoding="utf-8")))
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as error:
        print(error, file=sys.stderr)
        return 2
    print(json.dumps(report, indent=2))
    return int(report["diagnosis"] != "reachable")


if __name__ == "__main__":
    raise SystemExit(main())
