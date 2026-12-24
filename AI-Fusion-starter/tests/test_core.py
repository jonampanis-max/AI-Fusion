import unittest
from ai_fusion.core import MockProvider, Router, Task


class RouterTests(unittest.TestCase):
    def setUp(self):
        self.router = Router([MockProvider("writer", frozenset({"writing"})),
                              MockProvider("reviewer", frozenset({"review", "synthesis"}))])

    def test_route(self):
        self.assertEqual(self.router.run(Task("hello", "writing")), "[writer] hello")

    def test_missing(self):
        with self.assertRaises(LookupError):
            self.router.run(Task("hello", "image"))

    def test_workflow(self):
        result = self.router.workflow([Task("hello", "writing")], "synthesis")
        self.assertIn("[reviewer]", result)
        self.assertIn("[writer] hello", result)

    def test_empty_workflow(self):
        with self.assertRaises(ValueError):
            self.router.workflow([], "synthesis")
