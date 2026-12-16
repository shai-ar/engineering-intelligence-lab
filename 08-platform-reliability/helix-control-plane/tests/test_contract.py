# Copyright © 2026 Shailesh Arora. All rights reserved.
import json
from pathlib import Path
import unittest

from helix.identity import ROUTES


class PublicContract(unittest.TestCase):
    def test_secure_routes(self):
        spec = json.loads((Path(__file__).parents[1] / "openapi.json").read_text())
        self.assertEqual(spec["security"], [{"clientCertificate": []}])
        declared = {(verb.upper(), route) for route, operations in spec["paths"].items()
                    for verb in operations}
        self.assertEqual(declared, set.union(*ROUTES.values()))
        self.assertNotIn("/admin/fault", spec["paths"])
        booking = spec["paths"]["/reservations"]["post"]
        self.assertTrue(booking["parameters"][0]["required"])
        schema = booking["requestBody"]["content"]["application/json"]["schema"]
        self.assertFalse(schema["additionalProperties"])
        self.assertEqual(set(schema["required"]), {"customer_id", "item_id"})
