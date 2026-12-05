import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from link_basket import reading_list  # noqa: E402


class ReadingListTest(unittest.TestCase):
    def test_groups_by_host_sorted(self):
        out = reading_list('https://b.com/x https://a.com/y')
        self.assertLess(out.index('## a.com'), out.index('## b.com'))

    def test_merges_links_differing_only_by_fragment(self):
        out = reading_list('https://a.com/page#one https://a.com/page#two')
        self.assertEqual(out.count('](<https://a.com/page>)'), 1)

    def test_host_case_is_normalised(self):
        out = reading_list('https://A.com/Page https://a.COM/Page')
        self.assertEqual(out.count('- [ ]'), 1)
        self.assertIn('https://a.com/Page', out)

    def test_stops_at_chinese_punctuation(self):
        out = reading_list('看这里https://a.com/post，然后（https://a.com/other）。')
        self.assertIn('<https://a.com/post>', out)
        self.assertIn('<https://a.com/other>', out)
        self.assertNotIn('，', out.split('\n', 1)[1])

    def test_strips_trailing_ascii_punctuation_and_parens(self):
        out = reading_list('(see https://a.com/x).')
        self.assertIn('<https://a.com/x>', out)

    def test_keeps_balanced_parentheses_in_url(self):
        out = reading_list('https://en.wikipedia.org/wiki/Python_(language)')
        self.assertIn('Python_(language)>', out)

    def test_skips_urls_with_credentials(self):
        out = reading_list('https://user:pass@a.com/x')
        self.assertNotIn('a.com', out)

    def test_label_from_slug(self):
        out = reading_list('https://a.com/blog/hello-world_again/')
        self.assertIn('[hello world again]', out)

    def test_no_links(self):
        self.assertEqual(reading_list('nothing here'), '# 链接整理 · 阅读清单\n')


if __name__ == '__main__':
    unittest.main()
