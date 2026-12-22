# Folio · Document study assistant

Folio turns short notes into grounded explanations, recall quizzes and timed revision plans. This Python project combines retrieval, prompt engineering, a bounded tool-selecting agent and the Gemini API. Open preview.mp4 for a 32-second walkthrough of local demo results.

![Live workflow](architecture.png)

## Run on Ubuntu
Use Python 3.11 or 3.12. From this folder run

    python3 demo.py
    python3 -m unittest -v
    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt
    python -m streamlit run app.py

The first two commands need only Python. Without a key the app uses simple intent rules and retrieved text. For AI mode set GEMINI_API_KEY in your server environment before starting Streamlit. A valid free-tier account with quota is required for no-charge generation. Keep billing disabled. Never upload credentials.

## Deploy a new Streamlit app
1. Create a GitHub repo named Folio-Study-Assistant. Upload these files directly at the root. Skip LinkedIn-draft.txt and any private files. Include sample.txt, gemini.py, core.py, app.py and requirements.txt.
2. Open https://share.streamlit.io and create a new app from the repo. Choose your actual branch, entry point app.py and Python 3.12 if available.
3. In Advanced settings → Secrets enter the following with a new private key. Do not use an exposed key.

       GEMINI_API_KEY = "replace-me"

4. Deploy and open the URL in a private window. Verify the page shows Gemini mode. Anyone with access can consume quota. Only use public notes. Google receives the question and previous topic, then selected passages with the request. No database persists uploads in this app.
5. Record the live checks below, add the video or a working link to this README and update the LinkedIn draft after testing. Submit GitHub, live app and LinkedIn post URLs.

## Design
- core.py splits pages into paragraphs and 110-word windows with 20 words of overlap. The in-memory TF-IDF index ranks passages by cosine similarity. This lexical method works best with shared vocabulary. For a broad wildcard query only the first three passages are used.
- In AI mode the first Gemini call selects one of three tools and rewrites the question into search terms. Only allowed tool names run. The planner uses validated sidebar values rather than model arithmetic. A second prompt asks for a grounded answer, two practice questions or a daily schedule. Each successful question uses at most two calls. No automatic paid fallback.
- gemini.py handles authentication, JSON output and service errors. Invalid citation IDs are rejected. Valid IDs do not establish that claims are true. Check source panels. Unsupported topics may still retrieve weak matches. No OCR. Follow-ups carry only the previous search topic. Clear chat or change documents to reset.
- app.py keeps the most recent ten exchanges for display. The generated answer is plain text. The 32-second video shows rule-based demo.py output, not a recording of the hosted AI interface.
- tests.txt records eight tests including mocked model calls. The deployed interface, real API and quota remain to be checked.

## Live demo script
Start on the supplied sample. Ask “Explain RAG”. Expand the citation and compare the passage. Ask “Quiz me on cosine similarity” and check the answer key. Set three days at 30 minutes, then ask “Plan revision for AI agent”. Verify 90 minutes and review the daily schedule. Ask “Explain volcanoes” to test missing evidence. Record what actually happens. Hide account details and all secrets.
