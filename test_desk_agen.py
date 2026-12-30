import unittest
from desk_agen import triage, response

class TriageTests(unittest.TestCase):
    def test_bug(self):
        self.assertEqual(triage('Crash on startup'), ['bug'])
    def test_multiple(self):
        self.assertEqual(triage('Add tests'), ['enhancement', 'testing'])
    def test_question(self):
        self.assertEqual(triage('How does this work?'), ['question'])
    def test_transparency(self):
        self.assertIn('not yet enabled', response('Hello'))

if __name__ == '__main__':
    unittest.main()
