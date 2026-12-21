import unittest
from tools.weekly_prices import update


class ImportTests(unittest.TestCase):
    def setUp(self):
        self.model = dict(id='sample', name='Sample', input=1, cached_input=.1, output=3)
        self.provider = dict(id='mistral', source={}, models=[self.model])
        self.header = 'Model Input Cached input Output '
        self.row = 'Sample $1.20 $0.11 $2.50 '

    def check(self, text):
        update(self.provider, text, '2026-12-28')

    def test_new_price(self):
        self.check(self.header + self.row)
        self.assertEqual(self.provider['source']['retrieved'], '2026-12-28')
        self.assertEqual([self.model[k] for k in ('input', 'output', 'cached_input')], [1.2, 2.5, .11])

    def test_missing_ambiguous_or_extreme(self):
        for text in (self.header, self.header + self.row * 2, self.row,
                     self.header + self.row.replace('1.20', '120')):
            with self.assertRaises(ValueError):
                self.check(text)
            self.assertNotIn('retrieved', self.provider['source'])
