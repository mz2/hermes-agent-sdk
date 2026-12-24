import runpy
import unittest
from pathlib import Path

check = runpy.run_path(str(Path(__file__).resolve().parents[1] / "scripts/check-edge-revisions"))["check"]


class EdgeRevisions(unittest.TestCase):
    def setUp(self):
        self.tested = [4, 1, 2, 3]
        self.entries = [
            {
                "channel": {
                    "name": "latest/edge",
                    "platform": {"name": "ubuntu", "channel": base, "architecture": arch},
                },
                "revision": {
                    "version": "1.1.1", "revision": number,
                    "download": {"sha3-384": "digest", "url": "url"},
                },
            }
            for number, (base, arch) in enumerate(
                [(base, arch) for base in ("24.04", "26.04") for arch in ("amd64", "arm64")], 1
            )
        ]

    def test_only_edge(self):
        self.entries.append({"channel": {"name": "latest/stable"}})
        self.assertEqual(sorted(check(self.entries, "1.1.1", self.tested)), [1, 2, 3, 4])

    def test_stale_or_incomplete_input(self):
        for tested in ([1, 2, 3], [1, 2, 3, 5], [1, 2, 3, 3]):
            with self.assertRaises(ValueError):
                check(self.entries, "1.1.1", tested)

    def test_mixed_versions(self):
        self.entries[0]["revision"]["version"] = "1.1.0"
        with self.assertRaises(ValueError):
            check(self.entries, "1.1.1", self.tested)

    def test_missing_or_duplicate_platform(self):
        for entries in (self.entries[1:], self.entries[1:] + self.entries[1:2]):
            with self.assertRaises(ValueError):
                check(entries, "1.1.1", self.tested)


if __name__ == "__main__":
    unittest.main()
