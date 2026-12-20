# build_vo_ep03.py - French voiceover for episode 3 with edge-tts, plus per-sentence timings (JSON).
# run: audio\.venv\Scripts\python.exe audio\build_vo_ep03.py [voice] [rate] [out_base]
#   default voice fr-FR-YvesNeural, rate -4%  ->  out\ep03_vo.mp3 + out\ep03_vo_sentences.json
import sys, json, asyncio, os
import edge_tts

VOICE = sys.argv[1] if len(sys.argv) > 1 else "fr-FR-YvesNeural"
RATE = sys.argv[2] if len(sys.argv) > 2 else "-4%"
BASE = sys.argv[3] if len(sys.argv) > 3 else os.path.join("out", "ep03_vo")
LIMIT = int(sys.argv[4]) if len(sys.argv) > 4 else 0          # >0: only the first N characters (voice samples)

text = open("script.txt", encoding="utf-8").read().split("SCRIPT:", 1)[1].strip()
if LIMIT:
    text = text[:LIMIT].rsplit(".", 1)[0] + "."


async def main():
    com = edge_tts.Communicate(text, VOICE, rate=RATE, boundary="SentenceBoundary")
    sents = []
    with open(BASE + ".mp3", "wb") as f:
        async for ch in com.stream():
            if ch["type"] == "audio":
                f.write(ch["data"])
            elif ch["type"] in ("SentenceBoundary", "WordBoundary"):
                sents.append({"t": ch["offset"] / 1e7, "d": ch["duration"] / 1e7, "text": ch["text"]})
    json.dump(sents, open(BASE + "_sentences.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("VO", VOICE, RATE, "sentences:", len(sents), "end %.1fs" % (sents[-1]["t"] + sents[-1]["d"]))


asyncio.run(main())
