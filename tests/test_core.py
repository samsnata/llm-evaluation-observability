import unittest
from src.core import redact,evaluate
class Tests(unittest.TestCase):
    def test_redaction(self): self.assertNotIn("test@example.com",redact("email test@example.com"))
    def test_groundedness(self): self.assertEqual(evaluate({"a":("source",),"b":()}).groundedness,.5)
if __name__=="__main__": unittest.main()
