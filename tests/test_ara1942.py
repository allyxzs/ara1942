import json, os, sys, threading, unittest, urllib.request
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from garden_harvest.core import plan, DEMO
from garden_harvest.grafico import grafico_svg
from garden_harvest.server import make_server
from garden_harvest.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")


class CoreTest(unittest.TestCase):
    def test_demo_tomato(self):
        r = plan(DEMO)
        self.assertEqual(r["crop"], "tomato")
        self.assertAlmostEqual(r["maturity_pct"], 82.9, places=1)  # 58/70
        self.assertEqual(r["days_to_harvest"], 12)
        self.assertAlmostEqual(r["expected_yield_kg"], 24.0)
        self.assertAlmostEqual(r["water_balance_l"], 0.0)

    def test_shade_slows_and_thirst(self):
        r = plan({"crop": "pepper", "plants": 4, "days_since_planting": 80,
                   "sun_hours": 4, "water_l_per_week": 4})
        self.assertLess(r["maturity_pct"], 100)
        self.assertIn("shade", r["warnings"])
        self.assertIn("thirsty", r["warnings"])

    def test_harvest_now_and_succession(self):
        r = plan({"crop": "lettuce", "plants": 10, "days_since_planting": 50,
                   "sun_hours": 7, "water_l_per_week": 20})
        self.assertEqual(r["maturity_pct"], 100.0)
        self.assertIn("harvest_now", r["warnings"])
        self.assertIn("succession", r["warnings"])

    def test_validation_and_grafico(self):
        with self.assertRaises(ValueError):
            plan({"crop": "kale", "plants": 1, "days_since_planting": 1,
                   "sun_hours": 8, "water_l_per_week": 5})
        with self.assertRaises(ValueError):
            plan(dict(DEMO, plants=0))
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertIn("strawberry", grafico_svg())


class I18nTest(unittest.TestCase):
    def test_page_parity_selector_localstorage(self):
        raw = PAGE.split("var I18N=")[1].split(";\nvar FIELDS")[0]
        i18n = json.loads(raw)
        self.assertEqual(sorted(i18n), ["en", "es", "pt"])
        keys = sorted(i18n["en"])
        self.assertEqual(sorted(i18n["pt"]), keys)
        self.assertEqual(sorted(i18n["es"]), keys)
        self.assertIn("localStorage", PAGE)
        self.assertIn("ara1942-lang", PAGE)
        for lab in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"'):
            self.assertIn(lab, PAGE)

    def test_readmes_link_each_other(self):
        for name in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, name), encoding="utf-8") as f:
                text = f.read()
            for other in ("README.md", "README.pt-BR.md", "README.es.md"):
                self.assertIn(other, text)


class ServerTest(unittest.TestCase):
    def test_health_demo_post(self):
        httpd = make_server(0)
        port = httpd.server_address[1]
        t = threading.Thread(target=httpd.serve_forever, daemon=True)
        t.start()
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/health") as r:
                health = json.load(r)
            self.assertEqual(health, {"ok": True, "agente": "ara1942", "porta": port})
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/demo") as r:
                self.assertEqual(json.load(r)["crop"], "tomato")
            req = urllib.request.Request(
                f"http://127.0.0.1:{port}/api/harvest",
                data=json.dumps({"crop": "zucchini", "plants": 4,
                                  "days_since_planting": 50, "sun_hours": 7,
                                  "water_l_per_week": 20}).encode(),
                headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req) as r:
                self.assertEqual(json.load(r)["crop"], "zucchini")
        finally:
            httpd.shutdown()
            httpd.server_close()


if __name__ == "__main__":
    unittest.main()
