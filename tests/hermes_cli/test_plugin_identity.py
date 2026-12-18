import unittest

from hermes_cli.plugin_identity import is_skipped_plugin_dir


class ForeignHarnessManifestDirTest(unittest.TestCase):
    def test_antigravity_and_muse(self):
        self.assertTrue(is_skipped_plugin_dir(".antigravity-plugin"))
        self.assertTrue(is_skipped_plugin_dir(".muse-plugin"))


if __name__ == "__main__":
    unittest.main()
