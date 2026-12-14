# Narration for the toon reel with VieNeu-TTS (local, CPU). One clip per sentence, narration text only.
# Sentences are placed at the old sentence starts (vo_timings_old.json) and pushed later only when the
# previous clip is still running; atempo (<= 1.1) if a scene would overrun. Writes vo_timings.json.
import json, os, shutil, subprocess, sys, time
import numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__))
FF = os.path.expanduser("~/venvs/manim/bin/ffmpeg")
FP = os.path.expanduser("~/venvs/manim/bin/ffprobe")
VOICE = os.environ.get("VN_VOICE", "Thiện Minh")
OLD = os.path.join(HERE, "vo_timings_old.json")
if not os.path.exists(OLD):
    shutil.copy(os.path.join(HERE, "vo_timings.json"), OLD)
old = json.load(open(OLD))
W = os.path.join(HERE, "media", "vo3"); os.makedirs(W, exist_ok=True)
SAMP = os.path.expanduser("~/teaching/_scratch/tts_samples"); os.makedirs(SAMP, exist_ok=True)
from vieneu import Vieneu
t0 = time.time(); tts = Vieneu(); print("load", round(time.time() - t0, 1), flush=True)

def dur(p):
    return float(subprocess.run([FP, "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                                capture_output=True, text=True).stdout)
def synth(text, out, voice=VOICE):
    if os.path.exists(out) and os.path.getsize(out) > 1000:
        return dur(out)
    t = time.time()
    audio = tts.infer(text, voice=voice)
    raw = out + ".raw.wav"
    sr = getattr(tts, "sample_rate", None) or getattr(tts, "sr", None) or 48000
    sf.write(raw, np.asarray(audio, dtype="float32"), sr)
    af = ("silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,areverse,"
          "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,areverse,"
          "loudnorm=I=-18:TP=-2:LRA=9")
    subprocess.run([FF, "-y", "-v", "error", "-i", raw, "-af", af, "-ar", "24000", "-ac", "1", out], check=True)
    os.remove(raw)
    d = dur(out); print("  synth", round(time.time() - t, 1), "s ->", round(d, 2), "s", flush=True)
    return d

# comparison samples (sentences from this reel) for two male voices
S3 = [old["scenes"][0]["sentences"][0]["text"], old["scenes"][3]["sentences"][3]["text"], old["scenes"][4]["sentences"][2]["text"]]
for vname in ("Thiện Minh", "Hải Đăng"):
    for k, s in enumerate(S3, 1):
        synth(s, os.path.join(SAMP, f"vieneu_{vname.replace(' ', '')}_{k}.wav"), vname)

GAP = 0.18
new = {"scenes": [], "total": old["total"]}
for sc in old["scenes"]:
    sid = sc["id"]; sc_end = sc["start"] + sc["len"] - 0.15
    clips = []
    for i, se in enumerate(sc["sentences"]):
        wav = os.path.join(W, f"{sid}_{i}.wav")
        print(sid, i, flush=True)
        clips.append((wav, synth(se["text"], wav)))
    def plan(speed):
        t = None; out = []
        for (wav, d), se in zip(clips, sc["sentences"]):
            dd = d / speed
            s = se["t0"] if t is None else max(se["t0"], t + GAP)
            out.append((s, s + dd)); t = s + dd
        return out
    sp = 1.0; pl = plan(sp)
    while pl[-1][1] > sc_end and sp < 1.1:
        sp = round(sp + 0.02, 2); pl = plan(sp)
    if pl[-1][1] > sc_end:
        print("WARNING overrun", sid, round(pl[-1][1] - sc_end, 2), "s at atempo", sp, flush=True)
    sents = []
    for (wav, d), (a, b), se in zip(clips, pl, sc["sentences"]):
        f = wav
        if sp > 1.0:
            f = wav.replace(".wav", f"_t{int(sp * 100)}.wav")
            subprocess.run([FF, "-y", "-v", "error", "-i", wav, "-af", f"atempo={sp}", f], check=True)
        sents.append({"text": se["text"], "t0": round(a, 3), "t1": round(b, 3), "wav": f})
    new["scenes"].append({"id": sid, "start": sc["start"], "len": sc["len"], "atempo": sp, "sentences": sents})
json.dump(new, open(os.path.join(HERE, "vo_timings.json"), "w"), ensure_ascii=False, indent=1)
print("DONE", round(time.time() - t0, 1), flush=True)

