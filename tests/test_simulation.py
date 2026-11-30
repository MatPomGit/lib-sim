import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from lib_sim import Scenario, simulate, demo

class SimulationTests(unittest.TestCase):
    def test_seed_and_bounds(self):
        a = simulate(Scenario())
        self.assertEqual(a, simulate(Scenario()))
        self.assertNotEqual(a["y"], simulate(Scenario(seed=43))["y"])
        self.assertEqual(len(a["x"]), len(a["y"]))
        self.assertTrue(all(0 <= v <= 1 for v in a["y"]))
        self.assertEqual(a["x"][-1], 80)
    def test_adaptation(self):
        a = simulate(Scenario(adaptation=0, noise=0))
        b = simulate(Scenario(adaptation=1, noise=0))
        self.assertEqual(a["y"][:51], b["y"][:51])
        self.assertLess(b["y"][100], a["y"][100])
    def test_invalid(self):
        for kwargs in ({"dt_s":0}, {"dt_s":float("nan")}, {"steps":10001},
                       {"steps":True}, {"noise":float("inf")}, {"seed":True}):
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                Scenario(**kwargs)
    def test_demo_contract(self):
        d = demo()
        self.assertIs(d["synthetic"], True)
        self.assertEqual(len(d["traces"]), 2)
        self.assertEqual(d["traces"][0]["x"], d["traces"][1]["x"])
