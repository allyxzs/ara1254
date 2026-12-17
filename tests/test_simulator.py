import json, os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from pricing_simulator.core import DEMO, simulate, grafico_svg
from pricing_simulator.web import PAGE, health
ROOT = os.path.join(os.path.dirname(__file__), "..")

class Core(unittest.TestCase):
    def test_demo_scenarios(self):
        r = simulate(DEMO)
        self.assertEqual(len(r["scenarios"]), 5)
        self.assertEqual(r["scenarios"][2]["changePct"], 0)
    def test_elasticity_volume(self):
        r = simulate({**DEMO, "changesPct": [10]})
        self.assertAlmostEqual(r["scenarios"][0]["volume"], 430.0)
    def test_best_and_break_even(self):
        r = simulate(DEMO)
        self.assertIn(r["summary"]["bestChangePct"], [-10, -5, 0, 5, 10])
        self.assertAlmostEqual(r["summary"]["breakEvenUnits"], 268.5, places=1)
    def test_invalid(self):
        with self.assertRaises(ValueError): simulate({"cost": 1})
        with self.assertRaises(ValueError): simulate({**DEMO, "price": 0})
    def test_grafico_deterministic(self):
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertIn("<svg", grafico_svg())
    def test_health(self):
        self.assertEqual(health(), {"ok": True, "agente": "ara1254", "porta": 12540})

class I18n(unittest.TestCase):
    KEYS = ["title","subtitle","hero1","hero2","hero3","run","demo","input","result","summary","items","ok","err","note","footer"]
    def test_three_dictionaries_same_keys(self):
        for lg in ("en:", "pt:", "es:"): self.assertIn(lg, PAGE)
        for k in self.KEYS:
            self.assertGreaterEqual(PAGE.count(f'"{k}"'), 3, k)
    def test_selector_localstorage_en_default(self):
        self.assertIn('data-lang="en"', PAGE); self.assertIn('data-lang="pt"', PAGE)
        self.assertIn('data-lang="es"', PAGE)
        self.assertIn('localStorage.getItem("ara1254-lang")||"en"', PAGE)
        self.assertIn('localStorage.setItem("ara1254-lang",lang)', PAGE)
    def test_readmes_exist_and_link(self):
        for name in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, name), encoding="utf-8") as f: txt = f.read()
            self.assertIn("README.pt-BR.md", txt); self.assertIn("README.es.md", txt)
            self.assertIn("assets/demo.gif", txt)

if __name__ == "__main__": unittest.main()
