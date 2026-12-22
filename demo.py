from pathlib import Path
from core import extract,run
parts=extract("sample.txt",Path(__file__).with_name("sample.txt").read_bytes())
questions=["Explain RAG","Quiz me on cosine similarity","Plan revision for AI agent","Explain volcanoes"]
def examples():
    for q in questions:
        item=run(parts,q)
        yield q,item["tool"],item["time"],item["answer"]
if __name__=="__main__":
    for example in examples():
        print(*example,sep="\n")
