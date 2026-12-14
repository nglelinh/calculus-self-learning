# Re-synthesize narration per sentence with NO style prompt (Gemini read the old prompt aloud).
# Each sentence is placed at the sentence start time the Blender visuals are keyed to
# (vo_timings_old.json), pushed later only when the previous clip is still running.
# Writes vo_timings.json (scene start/len unchanged; sentence t0/t1 from the real clips).
import json, os, shutil, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.expanduser("~/teaching/skills/course-manim-voice/scripts"))
from vo_gemini import synth_segment, probe_duration
FF = os.path.expanduser("~/venvs/manim/bin/ffmpeg")
OLD = os.path.join(HERE, "vo_timings_old.json")
if not os.path.exists(OLD):
    shutil.copy(os.path.join(HERE, "vo_timings.json"), OLD)
old = json.load(open(OLD))
W = os.path.join(HERE, "media", "vo2"); os.makedirs(W, exist_ok=True)
GAP = 0.18
new = {"scenes": [], "total": old["total"], "clips": []}
for sc in old["scenes"]:
    sid = sc["id"]; sc_start = sc["start"]; sc_end = sc["start"] + sc["len"] - 0.15
    clips = []
    for i, se in enumerate(sc["sentences"]):
        wav = os.path.join(W, f"{sid}_{i}.wav")
        d, used = synth_segment(se["text"], wav, style_prompt="")
        clips.append([wav, d])
        print(sid, i, round(d, 2), used, flush=True)
    # plan: start at max(old t0, prev end + GAP); if the scene overruns, atempo (<= 1.1) on all
    def plan(speed):
        t = None; out = []
        for (wav, d), se in zip(clips, sc["sentences"]):
            dd = d / speed
            s = se["t0"] if t is None else max(se["t0"], t + GAP)
            out.append((s, s + dd)); t = s + dd
        return out
    sp = 1.0
    pl = plan(sp)
    while pl[-1][1] > sc_end and sp < 1.1:
        sp = round(sp + 0.02, 2); pl = plan(sp)
    if pl[-1][1] > sc_end:
        print("WARNING overrun", sid, round(pl[-1][1] - sc_end, 2), "s at atempo", sp, flush=True)
    sents = []; files = []
    for k, ((wav, d), (a, b), se) in enumerate(zip(clips, pl, sc["sentences"])):
        f = wav
        if sp > 1.0:
            f = wav.replace(".wav", f"_t{int(sp*100)}.wav")
            subprocess.run([FF, "-y", "-v", "error", "-i", wav, "-af", f"atempo={sp}", f], check=True)
        sents.append({"text": se["text"], "t0": round(a, 3), "t1": round(b, 3), "wav": f})
        files.append((f, round(a, 3)))
    new["scenes"].append({"id": sid, "start": sc["start"], "len": sc["len"], "atempo": sp, "sentences": sents})
json.dump(new, open(os.path.join(HERE, "vo_timings.json"), "w"), ensure_ascii=False, indent=1)
print("DONE")

