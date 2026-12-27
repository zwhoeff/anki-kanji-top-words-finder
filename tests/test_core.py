import unittest
from core import extract_kanji, parse_frequency, order_notes, managed_tags, quote_search
from config import Settings

class RankingTests(unittest.TestCase):
    def test_extract_unique(self):
        self.assertEqual(extract_kanji('日日語 ABC'), ('日', '語'))

    def test_weighted_fallback(self):
        self.assertEqual(parse_frequency(['', '3', '5']), 6)
        self.assertEqual(parse_frequency(['4', '3', '5']), 4)

    def test_order(self):
        self.assertEqual(order_notes([3, 2, 1], {1:4,2:1,3:2}, False), [2,3,1])

    def test_managed_tags(self):
        self.assertEqual(managed_tags(['Nth_Words_Top_2','custom']), {'Nth_Words_Top_2'})

    def test_quote_search(self):
        self.assertEqual(quote_search('ab"c'), '"ab\\"c"')

class ConfigTests(unittest.TestCase):
    def test_example(self):
        import json
        from pathlib import Path
        data = json.loads((Path(__file__).parents[1] / 'config.json').read_text(encoding='utf-8'))
        conf = Settings.from_dict(data)
        self.assertEqual(conf.sort_fields, ('Frequency','',''))

if __name__ == '__main__': unittest.main()
