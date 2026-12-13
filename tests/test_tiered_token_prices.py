"""Regression checks for the GPT-6.3 Astra price table."""
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
from model_rich import render


class TieredTokenPricesTests(unittest.TestCase):
    def test_only_astra_63_gets_tiered_text_table(self):
        catalog = json.loads((ROOT / 'content/portraits.json').read_text())
        addon = ROOT / 'content/portrait-additions/gpt-6-3-astra.json'
        models = json.loads(addon.read_text())['models'] if addon.exists() else catalog['models']
        new = next(row for row in models if row['slug'] == 'gpt-6-3-astra')
        old = next(row for row in catalog['models'] if row['slug'] == 'gpt-6-astra')
        for technical in (False, True):
            body = render(new, catalog, technical)
            self.assertIn('class="tier-price-table"', body)
            self.assertIn('Bis einschließlich 272.000 Eingabe-Tokens', body)
            self.assertIn('<th scope="row">Batch*</th><td>8,00</td><td>30,00</td>', body)
            self.assertIn('<th scope="row">Fast*</th><td>32,00</td><td>120,00</td>', body)
            self.assertIn('<th scope="row">Schreiben · 12 Std.</th><td>20,00</td><td>40,00</td>', body)
            self.assertNotIn('class="tier-price-table"', render(old, catalog, technical))
