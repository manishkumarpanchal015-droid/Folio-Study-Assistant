from unittest import TestCase
from unittest.mock import Mock
from core import run,extract,budget
from pathlib import Path
P=extract("sample.txt",Path(__file__).with_name("sample.txt").read_bytes())
class TestFolio(TestCase):
    def test_local(self):
        self.assertEqual(run(P,"Explain RAG")["hits"][0][0],1)
    def test_memory(self):
        self.assertEqual(run(P,"Quiz me on it",previous="RAG")["query"],"RAG")
    def test_tool(self):
        self.assertIn("90 min",run(P,"Plan RAG")["time"])
    def test_no_hit(self):
        self.assertEqual(run(P,"volcanoes")["hits"],[])
    def test_limit(self):
        with self.assertRaises(ValueError): budget(0,60)
    def test_agent(self):
        mock=Mock(side_effect=[("quiz|cosine",10),("What does cosine compare? Directions [2]",20)])
        out=run(P,"quiz me",key="mock",llm=mock)
        self.assertEqual(out["tokens"],30)
        self.assertIn("Directions",out["answer"])
    def test_bad_source(self):
        m=Mock(side_effect=[("explain|RAG",1),("Bad [100]",2)])
        self.assertIn("Could not verify",run(P,"RAG",key="mock",llm=m)["answer"])
    def test_bad_tool(self):
        with self.assertRaises(ValueError):
            run(P,"test",key="mock",llm=lambda *a:("run|sql",1))
