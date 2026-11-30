"""Cross-runtime numerical contract; Node is a test-only optional tool."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from lib_sim import Scenario, simulate
from lib_sim.interactive import RECOVERY_JS, browser_inputs

class BrowserModelTests(unittest.TestCase):
    def test_browser_inputs(self):
        data = browser_inputs()
        self.assertEqual(data, browser_inputs())
        self.assertEqual(len(data["x"]), len(data["noise"]))
        self.assertTrue(all(-1 <= v <= 1 for v in data["noise"]))

    @unittest.skipUnless(shutil.which("node"), "Node unavailable; JS parity not run")
    def test_python_js_parity(self):
        data = browser_inputs()
        cases = [(0.65,0.8,0.03), (0,0,0), (1,1,1), (0.25,0.3,0.5)]
        script = RECOVERY_JS + "\nconst data=" + json.dumps(data) + ";\n"
        script += "const cases=" + json.dumps(cases) + ";\n"
        script += "console.log(JSON.stringify(cases.map(p=>recoveryValues(data.x,data.noise,...p))));"
        result = subprocess.run(["node", "-e", script], capture_output=True,
                                text=True, check=True, timeout=15)
        actual = json.loads(result.stdout)
        for (c,a,n), values in zip(cases,actual,strict=True):
            expected = simulate(Scenario(challenge=c,adaptation=a,noise=n))["y"]
            self.assertEqual(len(expected),len(values))
            for x,y in zip(expected,values,strict=True):
                self.assertAlmostEqual(x,y,places=12)
