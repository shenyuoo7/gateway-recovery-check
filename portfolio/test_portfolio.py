import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


def snapshot(carrier=1, wan_up=True, addresses=None):
    return {
        "system_board": {"board_name": "openwrt,one"},
        "wan_status": {"up": wan_up, "device": "eth0", "l3_device": "eth0",
                       "ipv4-address": addresses if addresses is not None else [{"address": "192.0.2.2", "mask": 24}]},
        "carrier": {"eth0": carrier}, "probe": {"gateway": True, "upstream": False},
    }


class GatewayTriageTests(unittest.TestCase):
    def run_triage(self, row):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "snapshot.json"
            source.write_text(json.dumps(row))
            return subprocess.run([sys.executable, "-B", str(Path(__file__).with_name("gateway_triage.py")),
                                   str(source)], capture_output=True, text=True)

    def test_carrier_failure_takes_priority_over_address_failure(self):
        result = self.run_triage(snapshot(carrier=0, wan_up=False, addresses=[]))
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertEqual(json.loads(result.stdout)["diagnosis"], "no_carrier")

    def test_live_link_and_gateway_isolates_upstream_probe_failure(self):
        result = self.run_triage(snapshot())
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertEqual(json.loads(result.stdout)["diagnosis"], "upstream_probe_failed")

    def test_disconnected_wan_uses_board_physical_port_without_netifd_device(self):
        row = snapshot(carrier=0, wan_up=False, addresses=[])
        del row["wan_status"]["device"]
        del row["wan_status"]["l3_device"]
        result = self.run_triage(row)
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertEqual(json.loads(result.stdout)["diagnosis"], "no_carrier")

    def test_missing_carrier_evidence_does_not_guess(self):
        row = snapshot()
        row["carrier"] = {}
        result = self.run_triage(row)
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("carrier", result.stderr)


if __name__ == "__main__":
    unittest.main()
