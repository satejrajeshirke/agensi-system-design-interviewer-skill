import unittest
from scripts.mod import next_prompt
class T(unittest.TestCase):
    def test_p(self): self.assertIn("QPS", next_prompt("URL shortener"))
