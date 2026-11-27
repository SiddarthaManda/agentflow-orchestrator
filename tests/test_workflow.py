import unittest
from agentflow import Agent, Workflow

class Tests(unittest.TestCase):
    def test_context(self):
        w = Workflow([Agent('a', lambda c: c['x']+1), Agent('b', lambda c: c['a']*2)])
        self.assertEqual(w.run({'x': 2})['b'], 6)
        self.assertEqual(len(w.events), 2)
    def test_retry(self):
        values = iter([0, 1])
        w = Workflow([Agent('a', lambda c: next(values), bool)])
        self.assertEqual(w.run({})['a'], 1)
        self.assertEqual(w.events[0]['status'], 'failed')
    def test_failure(self):
        w = Workflow([Agent('a', lambda c: None, bool, 0)])
        with self.assertRaises(ValueError): w.run({})
    def test_approval(self):
        w = Workflow([Agent('a', lambda c: 1, approve=lambda v: False)])
        with self.assertRaises(PermissionError): w.run({})
    def test_duplicate(self):
        with self.assertRaises(ValueError): Workflow([Agent('a', bool), Agent('a', bool)])
