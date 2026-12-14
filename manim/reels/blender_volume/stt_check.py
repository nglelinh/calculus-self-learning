import base64, json, os, ssl, sys, urllib.request, difflib, re, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__))
key = os.environ["GEMINI_API_KEY"]
TM = json.load(open(os.path.join(HERE, "vo_timings.json")))
def norm(s):
    s = unicodedata.normalize("NFC", s.lower())
    return re.sub(r"[^\w\s]", "", s).split()
def stt(path):
    b = base64.b64encode(open(path, "rb").read()).decode()
    body = {"contents": [{"parts": [{"inline_data": {"mime_type": "audio/wav", "data": b}},
            {"text": "Chép lại chính xác lời nói trong đoạn âm thanh này bằng tiếng Việt. Chỉ trả về lời chép, không thêm gì khác. Nếu có lời nói tiếng Anh hay lời hướng dẫn, vẫn chép lại."}]}]}
    last = None
    for model in ("gemini-2.5-flash", "gemini-2.0-flash", "gemini-flash-latest"):
        req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
              data=json.dumps(body).encode(), headers={"Content-Type": "application/json", "x-goog-api-key": key})
        try:
            ctx = ssl.create_default_context(cafile="/etc/ssl/certs/ca-certificates.crt")
            r = json.load(urllib.request.urlopen(req, context=ctx, timeout=120))
            return r["candidates"][0]["content"]["parts"][0]["text"].strip(), model
        except Exception as e:
            last = str(e)
    return "ERR " + str(last), None
res = []; bad = 0; n = 0
for sc in TM["scenes"]:
    for i, se in enumerate(sc["sentences"]):
        txt, model = stt(se["wav"])
        ratio = difflib.SequenceMatcher(None, norm(se["text"]), norm(txt)).ratio()
        extra = [w for w in norm(txt) if w not in set(norm(se["text"]))]
        n += 1
        flag = ratio < 0.8
        bad += flag
        res.append({"scene": sc["id"], "i": i, "ratio": round(ratio, 2), "stt": txt, "expected": se["text"], "model": model})
        if flag: print("LOW", sc["id"], i, round(ratio, 2), "|", se["text"], "|", txt, flush=True)
json.dump(res, open(os.path.join(HERE, "media", "stt_check.json"), "w"), ensure_ascii=False, indent=1)
print("clips", n, "low", bad, "mean ratio", round(sum(r["ratio"] for r in res) / n, 3), "models", set(r["model"] for r in res))

