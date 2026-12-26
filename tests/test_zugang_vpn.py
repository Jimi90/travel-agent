"""Kompass darf nur im Tailnet erreichbar sein (Tailscale Serve), nie öffentlich (Funnel)."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class ZugangTest(unittest.TestCase):
    def test_kein_funnel(self):
        serve = json.loads((ROOT / "tailscale-serve.json").read_text(encoding="utf-8"))
        self.assertNotIn("AllowFunnel", serve)
        proxy = serve["Web"]["${TS_CERT_DOMAIN}:443"]["Handlers"]["/"]["Proxy"]
        self.assertEqual(proxy, "http://kompass:8000")

    def test_kein_offener_port(self):
        compose = (ROOT / "docker-compose.yaml").read_text(encoding="utf-8")
        self.assertNotIn("ports:", compose)
