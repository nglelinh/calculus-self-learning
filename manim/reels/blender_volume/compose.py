# Captions + final encode for the toon reel.
#   python compose.py silent   -> public/videos/reels/calc-0601-volume-toon.mp4 (no audio) + .vtt
#   python compose.py voice    -> same file with the Vietnamese voiceover muxed in
import json, os, re, subprocess, sys, glob
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
OUT = os.path.join(REPO, "public", "videos", "reels", "calc-0601-volume-toon.mp4")
FF = os.path.expanduser("~/venvs/manim/bin/ffmpeg")
TM = json.load(open(os.path.join(HERE, "vo_timings.json")))
MEDIA = os.path.join(HERE, "media")

def ts_ass(t):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"
def ts_vtt(t):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h:02d}:{m:02d}:{s:06.3f}"

def chunks(sentence, maxw=3):
    # split at punctuation first, then into groups of <= maxw words
    out = []
    for part in re.split(r"(?<=[,.:?!])\s+", sentence.strip()):
        w = part.split()
        n = max(1, -(-len(w) // maxw))
        size = -(-len(w) // n)
        for i in range(0, len(w), size):
            out.append(" ".join(w[i:i + size]))
    return out


def hexbgr(c):
    r, g, b = [max(0, min(255, int(round(x * 255)))) for x in c[:3]]
    return f"&H{b:02X}{g:02X}{r:02X}&"

def label_events():
    """2D overlay for every on-screen label (always on top of the 3D picture, crisp at 1080p).
    Rows sit in the upper part of the frame, above the caption band (y ~ 1140-1290) and the
    bottom third; x follows the label's old screen x; rows are chosen so labels that are on screen
    at the same time never overlap."""
    labs = json.load(open(os.path.join(HERE, "labels.json")))
    total_f = int(round(TM["total"] * 30)) + 1
    ROWS = [150 + 118 * k for k in range(8)]          # 150 .. 976
    placed = []; ev = []
    for L in sorted(labs, key=lambda l: (l["f_in"], l["sy"])):
        f0, f1 = L["f_in"], (L["f_out"] or total_f)
        t0, t1 = (f0 - 1) / 30.0, (f1 - 1) / 30.0
        body = L["body"]
        px = max(70, int(L["size"] * 125))
        px = min(px, int(980 / (0.66 * max(len(body), 1))))
        w = 0.66 * px * len(body)
        x = min(max(L["sx"] * 1080, w / 2 + 40), 1080 - w / 2 - 40)
        want = 150 + (min(max(L["sy"], 0.0), 1.0) * 1920 - 150) * 0.40
        order = sorted(range(len(ROWS)), key=lambda k: abs(ROWS[k] - want))
        row = None
        for k in order:
            clash = any(p["k"] == k and p["t0"] < t1 + 0.1 and t0 < p["t1"] + 0.1 and abs(p["x"] - x) < (p["w"] + w) / 2 + 30
                        for p in placed)
            if not clash: row = k; break
        if row is None: row = order[0]
        placed.append(dict(k=row, t0=t0, t1=t1, x=x, w=w))
        y = ROWS[row]
        tags = (r"{\an5\pos(%d,%d)\fnDejaVu Sans\b1\fs%d\1c%s\3c&H1A0E0E&\bord7\shad2\fscx55\fscy55\fad(0,140)"
                r"\t(0,110,\fscx118\fscy118)\t(110,200,\fscx100\fscy100)}" % (x, y, px, hexbgr(L["color"])))
        ev.append(f"Dialogue: 2,{ts_ass(t0)},{ts_ass(t1)},Cap,,0,0,0,,{tags}{body}")
    return ev

def build_subs():
    ass = ["[Script Info]", "ScriptType: v4.00+", "PlayResX: 1080", "PlayResY: 1920", "WrapStyle: 2", "",
           "[V4+ Styles]",
           "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
           "Style: Cap,Lato Black,92,&H00FFFFFF,&H00FFFFFF,&H00100808,&H80000000,1,0,0,0,100,100,0,0,1,8,3,5,40,40,0,1",
           "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
    vtt = ["WEBVTT", ""]
    n = 0
    for scn in TM["scenes"]:
        for se in scn["sentences"]:
            t0, t1 = se["t0"], se["t1"] - 0.08
            n += 1
            vtt += [str(n), f"{ts_vtt(se['t0'])} --> {ts_vtt(se['t1'])}", se["text"], ""]
            cs = chunks(se["text"])
            L = [len(c) + 4 for c in cs]; tot = sum(L); acc = 0.0
            for c, l in zip(cs, L):
                a = t0 + (t1 - t0) * acc / tot; acc += l
                b = t0 + (t1 - t0) * acc / tot
                pop = r"{\an5\pos(540,1210)\fscx80\fscy80\t(0,90,\fscx106\fscy106)\t(90,160,\fscx100\fscy100)}"
                ass.append(f"Dialogue: 0,{ts_ass(a)},{ts_ass(b)},Cap,,0,0,0,,{pop}{c}")
    ass += label_events()
    open(os.path.join(MEDIA, "captions.ass"), "w").write("\n".join(ass) + "\n")
    open(OUT.replace(".mp4", ".vtt"), "w").write("\n".join(vtt))

def silent():
    parts = sorted(glob.glob(os.path.join(MEDIA, "parts", "p_*.mp4")))
    lst = os.path.join(MEDIA, "parts.txt")
    open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    build_subs()
    vf = "scale=1080:1920:flags=lanczos,ass=" + os.path.join(MEDIA, "captions.ass")
    subprocess.run([FF, "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, "-vf", vf,
                    "-c:v", "libx264", "-crf", "27", "-maxrate", "520k", "-bufsize", "1500k", "-preset", "slow", "-pix_fmt", "yuv420p",
                    "-movflags", "+faststart", "-an", OUT], check=True)
    subprocess.run(["cp", OUT, os.path.join(MEDIA, "silent.mp4")], check=True)
    print("wrote", OUT)

def voice():
    sys.path.insert(0, os.path.expanduser("~/teaching/skills/course-manim-voice/scripts"))
    os.environ["PATH"] = os.path.dirname(FF) + ":" + os.environ["PATH"]
    from vo_gemini import build_vo_track, mux, probe_duration
    silent_mp4 = os.path.join(MEDIA, "silent.mp4")
    dur = probe_duration(silent_mp4)
    segs = [(s["wav"], s["audio_start"]) for s in TM["scenes"]]
    m4a = os.path.join(MEDIA, "vo.m4a")
    build_vo_track(segs, dur, m4a)
    tmp = OUT + ".tmp.mp4"
    subprocess.run([FF, "-y", "-v", "error", "-i", silent_mp4, "-i", m4a, "-map", "0:v:0", "-map", "1:a:0",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "64k", "-shortest", "-movflags", "+faststart", tmp], check=True)
    os.replace(tmp, OUT)
    print("muxed", OUT, probe_duration(OUT))


def voice_sentences(src_video, out_video):
    """Mix the per-sentence clips (vo_timings.json) into one track and mux it onto src_video."""
    os.environ["PATH"] = os.path.dirname(FF) + ":" + os.environ["PATH"]
    dur = float(subprocess.run([os.path.join(os.path.dirname(FF), "ffprobe"), "-v", "error", "-show_entries", "format=duration",
                                "-of", "csv=p=0", src_video], capture_output=True, text=True).stdout)
    segs = [(se["wav"], se["t0"]) for sc in TM["scenes"] for se in sc["sentences"]]
    inputs = ["-f", "lavfi", "-t", f"{dur:.3f}", "-i", "anullsrc=r=24000:cl=mono"]
    fl, lab = [], ["[0:a]"]
    for k, (w, t) in enumerate(segs, 1):
        inputs += ["-i", w]; ms = int(round(t * 1000))
        fl.append(f"[{k}:a]adelay={ms}|{ms}[a{k}]"); lab.append(f"[a{k}]")
    fc = ";".join(fl) + f";{''.join(lab)}amix=inputs={len(lab)}:duration=first:normalize=0[aout]"
    m4a = os.path.join(MEDIA, "vo.m4a")
    subprocess.run([FF, "-y", "-v", "error", *inputs, "-filter_complex", fc, "-map", "[aout]", "-t", f"{dur:.3f}",
                    "-c:a", "aac", "-b:a", "64k", m4a], check=True)
    tmp = out_video + ".tmp.mp4"
    subprocess.run([FF, "-y", "-v", "error", "-i", src_video, "-i", m4a, "-map", "0:v:0", "-map", "1:a:0",
                    "-c:v", "copy", "-c:a", "copy", "-shortest", "-movflags", "+faststart", tmp], check=True)
    os.replace(tmp, out_video)
    print("muxed", out_video, dur)

def write_vtt():
    vtt = ["WEBVTT", ""]; n = 0
    for sc in TM["scenes"]:
        for se in sc["sentences"]:
            n += 1
            vtt += [str(n), f"{ts_vtt(se['t0'])} --> {ts_vtt(se['t1'])}", se["text"], ""]
    open(OUT.replace(".mp4", ".vtt"), "w").write("\n".join(vtt))

def final():
    parts = sorted(glob.glob(os.path.join(MEDIA, "parts", "p_*.mp4")))
    lst = os.path.join(MEDIA, "parts.txt")
    open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    build_subs(); write_vtt()
    vf = "scale=1080:1920:flags=lanczos,ass=" + os.path.join(MEDIA, "captions.ass")
    web = os.path.join(MEDIA, "silent.mp4"); hq = os.path.join(MEDIA, "hq_silent.mp4")
    subprocess.run([FF, "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, "-vf", vf, "-c:v", "libx264", "-crf", "27",
                    "-maxrate", "520k", "-bufsize", "1500k", "-preset", "slow", "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-an", web], check=True)
    subprocess.run([FF, "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, "-vf", vf, "-c:v", "libx264", "-crf", "20",
                    "-preset", "medium", "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-an", hq], check=True)
    voice_sentences(web, OUT)
    voice_sentences(hq, os.path.expanduser("~/teaching/_scratch/the-tich-toon-full.mp4"))

if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "interim":   # new audio on the already encoded silent.mp4 (captions burned in earlier)
        write_vtt(); voice_sentences(os.path.join(MEDIA, "silent.mp4"), OUT)
    else:
        {"silent": silent, "voice": voice, "subs": build_subs, "final": final}[cmd]()



