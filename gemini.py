import urllib.request as web
from urllib.error import HTTPError
import json

URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent"

def ask(key, history, question, rules, limit):
    if not key:
        raise ValueError("Add GEMINI_API_KEY in Streamlit Secrets.")
    if not question.strip() or len(question)>1500:
        raise ValueError("Enter 1 to 1500 characters.")
    def turn(role, text):
        return {"role":role, "parts":[{"text":text}]}
    contents=[]
    for q,a in history[-4:]:
        contents.extend([turn("user",q),turn("model",a)])
    contents.append(turn("user",question))
    body={"contents":contents,
          "systemInstruction":{"parts":[{"text":rules[:500]+" Return a JSON object containing the answer as a string."}]},
          "generationConfig":{"maxOutputTokens":limit,"responseMimeType":"application/json",
             "responseSchema":{"type":"OBJECT","properties":{"answer":{"type":"STRING"}},"required":["answer"]}}}
    try:
        request=web.Request(URL,json.dumps(body).encode(),{"Content-Type":"application/json","x-goog-api-key":key})
        with web.urlopen(request,timeout=40) as response:
            data=json.load(response)
        candidate=data["candidates"][0]
        if candidate.get("finishReason")=="MAX_TOKENS":
            raise RuntimeError("Answer exceeded the limit. Ask for a shorter answer.")
        text="".join(p.get("text","") for p in candidate["content"]["parts"] if not p.get("thought"))
        answer=json.loads(text)["answer"]
        if not isinstance(answer,str) or not answer.strip():
            raise TypeError()
        return answer,int(data.get("usageMetadata",{}).get("totalTokenCount",0))
    except HTTPError as e:
        raise RuntimeError({429:"Free quota or rate limit reached. Wait before retrying.",
            403:"Check project eligibility and API key permissions. Keep billing off.",
            400:"Check API key and request settings.",404:"Model unavailable. Check model access."}.get(e.code,"Gemini service unavailable.")) from None
    except OSError:
        raise RuntimeError("Network error. Try again later.") from None
    except (AttributeError,KeyError,IndexError,ValueError,TypeError):
        raise RuntimeError("No usable structured reply. Try a shorter or different question.") from None
