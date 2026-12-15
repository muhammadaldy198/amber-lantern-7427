import os
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import main


class EntryTest(unittest.TestCase):
    def test_line_gate_and_mechanism(self):
        self.assertTrue(1 <= len(main.LINE) <= 140)
        self.assertNotIn("\n", main.LINE)
        self.assertTrue(main.LINE.startswith("Own Doorbell Day — "))
        self.assertIn("wait to be let in", main.LINE)
        self.assertTrue(main.LINE.endswith("for your guest."))
        self.assertEqual(main.validate(main.LINE), main.LINE)
        with self.assertRaises(SystemExit):
            main.validate("x" * 141)
        with self.assertRaises(SystemExit):
            main.validate("no name separator here")

    def test_grader_sim(self):
        with tempfile.TemporaryDirectory() as d:
            env = dict(os.environ, MAKEFUN_OUTPUT_DIR=d)
            env.pop("ENTRY_OUTPUT", None)
            here = os.path.dirname(os.path.abspath(__file__))
            subprocess.run(
                [sys.executable, "-P", "-s", os.path.join(here, "main.py")],
                cwd="/", env=env, check=True)
            data = open(os.path.join(d, "entry.txt"), "rb").read()
            self.assertEqual(data, main.LINE.encode("utf-8"))
            self.assertFalse(data.endswith(b"\n"))


if __name__ == "__main__":
    unittest.main()
