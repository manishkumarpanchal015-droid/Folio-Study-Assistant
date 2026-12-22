import streamlit as st
from pathlib import Path
from core import extract,run
import hashlib,os

st.set_page_config(page_title="Folio | Study assistant",page_icon="📖")
try:
    key=os.getenv("GEMINI_API_KEY") or st.secrets.get("GEMINI_API_KEY","")
except FileNotFoundError:
    key=""
s=st.session_state
st.title("Folio")
st.caption("Ask your notes • Practice recall • Plan revision")
file=st.file_uploader("Use your own notes or try the sample below",type=["txt","md","pdf"])
name,raw=(file.name,file.getvalue()) if file else ("sample.txt",Path(__file__).with_name("sample.txt").read_bytes())
identity=(name,hashlib.sha256(raw).hexdigest())
if s.get("identity")!=identity:
    s.update(identity=identity,history=[])
try:
    parts=extract(name,raw)
except Exception:
    st.error("Use a readable text PDF, TXT or Markdown file under 3 MB, 30 pages and 80,000 characters.")
    st.stop()
with st.expander(f"{name} · {len(parts)} passages"):
    for i,(p,t) in enumerate(parts,1):
        st.text(f"[{i}] Page {p} · {t}")
with st.expander("Study plan settings"):
    days=st.slider("Days",1,14,3)
    minutes=st.slider("Minutes per day",10,120,30,5)
    st.caption("These controls set the schedule, even if your message specifies other times.")
if key:
    st.caption("Gemini mode · Requests, prior topic and selected passages go to Google. Use public notes only.")
else:
    st.warning("Local preview • Rules and excerpts only. Set GEMINI_API_KEY in Streamlit Secrets for AI mode.")
if st.button("Clear chat"):
    s.history=[]
if not s.history:
    st.write('Try “Explain RAG”, then “Quiz me on it” or “Plan revision for RAG”.')
def show(item):
    st.chat_message("user").text(item["question"])
    with st.chat_message("assistant"):
        st.caption(f'{item["tool"].title()} · {item["query"]} · {item["tokens"]} tokens')
        if item["time"]: st.write(item["time"])
        st.text(item["answer"])
        for i,p,t in item["hits"]:
            with st.expander(f"Source [{i}] · page {p}"):
                st.text(t)
for item in s.history: show(item)
if q:=st.chat_input("Ask about your notes",max_chars=600):
    try:
        with st.spinner("Checking your notes…"):
            result=run(parts,q,days,minutes,s.history[-1]["query"] if s.history else "",key)
        s.history=(s.history+[result])[-10:]
        show(result)
    except (ValueError,RuntimeError) as e:
        st.error(str(e))
