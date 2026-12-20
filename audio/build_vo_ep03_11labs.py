# build_vo_ep03_11labs.py - episode 3 French VO with ElevenLabs (with-timestamps) + per-sentence timings.
# Reuses the sentence split of out\ep03_vo_sentences.json (edge-tts run) so shot boundaries can be remapped.
# run: python audio\build_vo_ep03_11labs.py [n_sentences|0] [out_base]     key: ELEVENLABS_API_KEY in .env
import sys, os, json, base64, subprocess, urllib.request, urllib.error

VOICE = "aQROLel5sQbj1vuIVi6B"
MODEL = "eleven_multilingual_v2"
N = int(sys.argv[1]) if len(sys.argv) > 1 else 0
BASE = sys.argv[2] if len(sys.argv) > 2 else os.path.join("out", "ep03_vo_11")
KEY = os.environ.get("ELEVENLABS_API_KEY") or [l.split("=", 1)[1].strip().strip("\"'")
                                              for l in open(".env", encoding="utf-8-sig") if l.startswith("ELEVENLABS_API_KEY")][0]
sents = [s["text"].strip() for s in json.load(open(os.path.join("out", "ep03_vo_sentences.json"), encoding="utf-8"))]
if N:
    sents = sents[:N]
chunks, cur = [], []
for s in sents:
    if cur and sum(len(x) + 1 for x in cur) + len(s) > 2200:
        chunks.append(cur); cur = []
    cur.append(s)
chunks.append(cur)

tmp = os.path.join("out", "_11"); os.makedirs(tmp, exist_ok=True)
out, t0, files = [], 0.0, []
for ci, ch in enumerate(chunks):
    text = " ".join(ch)
    body = {"text": text, "model_id": MODEL,
            "voice_settings": {"stability": 0.45, "similarity_boost": 0.8, "style": 0.25, "use_speaker_boost": True}}
    if ci > 0: body["previous_text"] = " ".join(chunks[ci - 1])[-600:]
    if ci + 1 < len(chunks): body["next_text"] = " ".join(chunks[ci + 1])[:300]
    req = urllib.request.Request("https://api.elevenlabs.io/v1/text-to-speech/%s/with-timestamps?output_format=mp3_44100_192" % VOICE,
                                 data=json.dumps(body).encode(), headers={"xi-api-key": KEY, "Content-Type": "application/json"})
    try:
        d = json.load(urllib.request.urlopen(req, timeout=300))
    except urllib.error.HTTPError as e:
        sys.exit("ElevenLabs %d: %s" % (e.code, e.read()[:400]))
    f = os.path.join(tmp, "c%02d.mp3" % ci)
    open(f, "wb").write(base64.b64decode(d["audio_base64"])); files.append(f)
    al = d["alignment"]; st, en = al["character_start_times_seconds"], al["character_end_times_seconds"]
    pos = 0
    for s in ch:
        a, b = pos, pos + len(s) - 1
        out.append({"t": round(t0 + st[a], 3), "d": round(en[b] - st[a], 3), "text": s})
        pos += len(s) + 1
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]))
    t0 += dur
    print("chunk", ci + 1, "/", len(chunks), "%.1fs" % dur)
lst = os.path.join(tmp, "list.txt")
open(lst, "w").write("".join("file '%s'\n" % os.path.abspath(f).replace("\\", "/") for f in files))
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c:a", "libmp3lame", "-b:a", "192k",
                BASE + ".mp3"], check=True)
json.dump(out, open(BASE + "_sentences.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("VO 11labs sentences:", len(out), "end %.1fs" % t0)
