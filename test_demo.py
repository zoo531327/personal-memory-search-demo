import unittest
from demo import SAMPLE, search, tokens, term_matches


class MemoryTests(unittest.TestCase):
    def test_rank(self):
        self.assertEqual([x[1] for x in search("RAG 引用", SAMPLE)], ["S1", "S4"])

    def test_subject(self):
        self.assertEqual(search("部署", SAMPLE), [])

    def test_no_source(self):
        self.assertEqual(search("RAG", [dict(SAMPLE[0], source="")]), [])

    def test_word_boundary(self):
        self.assertFalse(term_matches("rag", "storage"))

    def test_chinese(self):
        self.assertIn("引用", tokens("检查引用"))

    def test_empty(self):
        self.assertEqual(search("", SAMPLE), [])
