# Synthesize one Gemini TTS clip per scene, find sentence starts from pauses,
# write vo_timings.json (scene starts/durations, sentence starts) for the Blender scenes
# and captions. Usage: source ~/.config/gemini/tts.env; python build_vo.py
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.expanduser("~/teaching/skills/course-manim-voice/scripts"))
from vo_gemini import synth_segment, probe_duration
from vo_scripts_volume_toon import SCENES
FF = os.path.expanduser("~/venvs/manim/bin/ffmpeg")
WAV = os.path.join(HERE, "media", "vo"); os.makedirs(WAV, exist_ok=True)

import re as _re
def silences(path, noise="-35dB", d=0.22):
    p = subprocess.run([FF, "-hide_banner", "-i", path, "-af", f"silencedetect=noise={noise}:d={d}", "-f", "null", "-"],
                       capture_output=True, text=True)
    st = [float(x) for x in _re.findall(r"silence_start: ([\d.]+)", p.stderr)]
    ed = [(float(a), float(b)) for a, b in _re.findall(r"silence_end: ([\d.]+) \| silence_duration: ([\d.]+)", p.stderr)]
    return [(s, e, du) for s, (e, du) in zip(st, ed)]

LEAD, GAP = 0.5, 0.9
out = {"scenes": []}
t = 0.0
for sid, sents in SCENES:
    text = " ".join(sents)
    wav = os.path.join(WAV, sid + ".wav")
    dur, used = synth_segment(text, wav)
    sil = silences(wav)
    n = len(sents)
    # expected boundaries: share of characters mapped onto speech time (pauses excluded),
    # then snapped to the nearest pause end (sentences end with a pause)
    L = [len(s) for s in sents]; tot = sum(L)
    speech = [(0.0, dur)]
    sp, last = [], 0.0
    for s, e, du in sil:
        if s > last: sp.append((last, s))
        last = e
    if last < dur: sp.append((last, dur))
    speech_len = sum(b - a for a, b in sp) or dur
    def at_speech(x):
        acc = 0.0
        for a, b in sp:
            if acc + (b - a) >= x: return a + (x - acc)
            acc += b - a
        return dur
    cuts, acc, prev = [], 0, 0.0
    for l in L[:-1]:
        acc += l
        est = at_speech(speech_len * acc / tot)
        best = min((e for s, e, du in sil if e > prev + 0.8), key=lambda e: abs(e - est), default=est)
        if abs(best - est) > 1.5: best = est
        cuts.append(best); prev = best
    starts = [0.0] + cuts
    ends = cuts + [dur]
    scene_len = LEAD + dur + GAP
    out["scenes"].append({"id": sid, "start": round(t, 3), "len": round(scene_len, 3), "wav": wav,
                          "audio_start": round(t + LEAD, 3), "audio_len": round(dur, 3),
                          "sentences": [{"text": s, "t0": round(t + LEAD + a, 3), "t1": round(t + LEAD + b, 3)}
                                        for s, a, b in zip(sents, starts, ends)]})
    print(sid, round(dur, 2), "s, pauses", len(sil), used, flush=True)
    t += scene_len
out["total"] = round(t + 1.0, 3)
json.dump(out, open(os.path.join(HERE, "vo_timings.json"), "w"), ensure_ascii=False, indent=1)
print("TOTAL", out["total"])



