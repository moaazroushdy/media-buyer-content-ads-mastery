#!/usr/bin/env python3
"""Parameterized v6 episode renderer (generalized from owner-approved ep02_v6.html).

Usage:
  # Real render from per-scene VO clips (S01.wav..S09.wav, Gemini TTS Laomedeia/Charon):
  python3 render_episode_v6.py --episode ep01/episode.json --vo-dir ep01/vo --out ep01/part01_v6.mp4
  # Real render from a stitched master + durations:
  python3 render_episode_v6.py --episode ep02/episode.json --master-vo master_vo.wav \
      --durations durations.json --out part02_v6.mp4
  # Pipeline proof with placeholder silent VO (labelled TEST, never publish):
  python3 render_episode_v6.py --episode ep01/episode.json --silent-test --out ep01/TEST_silent.mp4

Frames: Chromium (CDP) 1920x1080 design scaled to 1280x720, deterministic GSAP seek
per frame via window.frameAt(scene, localT, caption). Arabic captions chunked <=4 words,
distributed across each scene's real VO duration by chunk length. Audio: clips joined
with 0.4s gaps (+1.2s CTA hold), loudnorm -14 LUFS / TP -1.5 (ep02 v6 gate).
Also writes <out>.timeline.json and <out>.captions.srt next to the mp4.
"""
import argparse, json, subprocess, sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from cdp import Browser

HERE = Path(__file__).parent
GAP, CTA_HOLD = 0.4, 1.2

def probe_dur(p):
    out = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                   "-of", "csv=p=0", str(p)], text=True)
    return float(out.strip())

def caption_cues(arabic, start, dur):
    words = arabic.split()
    chunks = [" ".join(words[i:i+4]) for i in range(0, len(words), 4)]
    weights = [max(len(c), 4) for c in chunks]; total = sum(weights)
    cues, t = [], start
    for c, w in zip(chunks, weights):
        d = dur * w / total
        cues.append(dict(start=round(t, 3), end=round(t + d, 3), text=c)); t += d
    return cues

def srt_time(s):
    h, s = divmod(s, 3600); m, s = divmod(s, 60)
    return f"{int(h):02d}:{int(m):02d}:{s:06.3f}".replace(".", ",")

def build_master(clips, durations, workdir):
    """Join VO clips with gaps + CTA hold, loudnorm. Returns master wav path."""
    inputs, filt, labels = [], [], []
    for i, (clip, dur) in enumerate(zip(clips, durations)):
        inputs += ["-i", str(clip)]
        pad = CTA_HOLD if i == len(clips) - 1 else GAP
        filt.append(f"[{i}:a]aresample=48000,apad=pad_dur={pad},atrim=0:{dur+pad:.3f}[a{i}]")
        labels.append(f"[a{i}]")
    filt.append("".join(labels) + f"concat=n={len(clips)}:v=0:a=1,loudnorm=I=-14:TP=-1.5:LRA=11[out]")
    master = Path(workdir) / "master_vo.wav"
    subprocess.check_call(["ffmpeg", "-y", "-v", "error", *inputs, "-filter_complex", ";".join(filt),
                           "-map", "[out]", str(master)])
    return master

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--episode", required=True)
    ap.add_argument("--vo-dir"); ap.add_argument("--master-vo"); ap.add_argument("--durations")
    ap.add_argument("--silent-test", action="store_true")
    ap.add_argument("--out", required=True); ap.add_argument("--fps", type=int, default=24)
    args = ap.parse_args()
    ep = json.loads(Path(args.episode).read_text(encoding="utf-8"))
    scenes = ep["scenes"]; out = Path(args.out); out.parent.mkdir(parents=True, exist_ok=True)
    workdir = tempfile.mkdtemp(prefix="v6render_")

    if args.vo_dir:
        clips = []
        for s in scenes:
            found = [Path(args.vo_dir) / f"{s['scene_id']}{ext}" for ext in (".wav", ".mp3", ".m4a")]
            found = [f for f in found if f.exists()]
            if not found: sys.exit(f"missing VO clip for {s['scene_id']} in {args.vo_dir}")
            clips.append(found[0])
        durations = [probe_dur(c) for c in clips]
        master = build_master(clips, durations, workdir)
    elif args.master_vo and args.durations:
        durations = json.loads(Path(args.durations).read_text())
        master = Path(args.master_vo)
    elif args.silent_test:
        durations = [s["en_words"] / 2.55 + 0.5 for s in scenes]  # ~153 wpm estimate
        total = sum(durations) + GAP * (len(scenes) - 1) + CTA_HOLD
        master = Path(workdir) / "silent.wav"
        subprocess.check_call(["ffmpeg", "-y", "-v", "error", "-f", "lavfi",
                               "-i", "anullsrc=r=48000:cl=stereo", "-t", f"{total:.3f}", str(master)])
        print(f"[TEST] silent placeholder VO, estimated durations, total {total:.1f}s — NOT publishable")
    else:
        sys.exit("give --vo-dir, or --master-vo + --durations, or --silent-test")

    # Timeline: scene starts, caption cues
    starts, t = [], 0.0
    for i, d in enumerate(durations):
        starts.append(t); t += d + (CTA_HOLD if i == len(durations) - 1 else GAP)
    total = t
    cues = []
    for s, st, d in zip(scenes, starts, durations):
        cues += caption_cues(s["arabic"], st, d)
    timeline = dict(episode=ep["episode"], title=ep["title"], fps=args.fps, total_s=round(total, 3),
                    silent_test=bool(args.silent_test),
                    scenes=[dict(scene_id=s["scene_id"], voice=s["voice"], start=round(st, 3),
                                 duration=round(d, 3)) for s, st, d in zip(scenes, starts, durations)],
                    caption_cues=cues)
    Path(str(out) + ".timeline.json").write_text(json.dumps(timeline, ensure_ascii=False, indent=2), encoding="utf-8")
    Path(str(out) + ".captions.srt").write_text(
        "\n\n".join(f"{i+1}\n{srt_time(c['start'])} --> {srt_time(c['end'])}\n{c['text']}"
                    for i, c in enumerate(cues)) + "\n", encoding="utf-8")

    html = (HERE / "template_v6.html").read_text(encoding="utf-8").replace(
        "__EPISODE_JSON__", json.dumps(ep, ensure_ascii=False))
    html_path = Path(workdir) / "episode_render.html"
    html_path.write_text(html, encoding="utf-8")
    (Path(workdir) / "gsap.min.js").write_bytes((HERE / "gsap.min.js").read_bytes())

    def scene_at(time):
        for i in range(len(scenes) - 1, -1, -1):
            if time >= starts[i]: return i, time - starts[i]
        return 0, time

    def caption_at(time):
        for c in cues:
            if c["start"] - 0.08 <= time < c["end"]: return c["text"]
        return ""

    browser = Browser(1280, 720)
    try:
        browser.goto(html_path.as_uri())
        browser.eval("document.body.style.transform='scale(0.6666667)'")
        ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "image2pipe", "-framerate", str(args.fps),
                               "-i", "-", "-i", str(master), "-c:v", "libx264", "-pix_fmt", "yuv420p",
                               "-crf", "19", "-preset", "medium", "-c:a", "aac", "-b:a", "160k",
                               "-shortest", str(out)], stdin=subprocess.PIPE)
        nframes = int(total * args.fps)
        for f in range(nframes):
            time = f / args.fps
            i, local = scene_at(time)
            browser.eval(f"frameAt({i},{local:.3f},{json.dumps(caption_at(time), ensure_ascii=False)})")
            ff.stdin.write(browser.screenshot_jpeg(88))
            if f % (args.fps * 15) == 0: print(f"frame {f}/{nframes} ({time:.0f}s/{total:.0f}s)", flush=True)
        ff.stdin.close(); ff.wait()
        if ff.returncode: sys.exit(f"ffmpeg failed {ff.returncode}")
    finally:
        browser.close()
    print(f"DONE {out} {probe_dur(out):.2f}s fps={args.fps} cues={len(cues)} silent_test={args.silent_test}")

if __name__ == "__main__":
    main()
