#!/usr/bin/env python3
"""Measure a rendered video against the story-motion-rules limits.

Usage: python measure.py <video.mp4> <out_dir> [--ffmpeg PATH] [--from S] [--to S]
Writes <out_dir>/metrics.json, <out_dir>/measure.md and contact sheets sheet_XX.png (10 fps, 6 s per sheet).
Needs Pillow. ffmpeg: --ffmpeg, else $FFMPEG, else `ffmpeg` on PATH (Remotion users: `npx remotion ffmpeg`).
"""
import argparse, json, os, shutil, subprocess, sys
from PIL import Image, ImageDraw

LIMITS = {  # keep in sync with RULES.md §5
    "max_shot_s": 4.0,          # a shot longer than this must have motion inside it
    "avg_shot_s": (1.3, 3.2),   # average shot length window
    "max_still_s": 1.8,         # longest run with (almost) nothing moving
    "still_diff": 0.35,         # mean abs grey diff per frame below this = still
    "cut_diff": 30.0,           # mean abs grey diff above this = cut
    "min_fill": 0.20,           # content bounding box share of the frame
    "max_low_fill_run_s": 2.5,  # longest run of samples below min_fill
    "logo_hold_s": (2.0, 4.0),
}

def ffmpeg_bin(arg):
    if arg: return arg.split()
    if os.environ.get("FFMPEG"): return os.environ["FFMPEG"].split()
    if shutil.which("ffmpeg"): return ["ffmpeg"]
    sys.exit("ffmpeg not found: pass --ffmpeg 'npx remotion ffmpeg' or set FFMPEG")

def frames(ff, video, w, h, fmt, fps=None, t0=None, t1=None):
    """Decode to a temporary PNG sequence (works with minimal ffmpeg builds that lack rawvideo), yield raw bytes."""
    import tempfile, glob
    vf = f"scale={w}:{h}"
    with tempfile.TemporaryDirectory() as tmp:
        cmd = ff + ["-v", "error"] + (["-ss", str(t0)] if t0 else []) + ["-i", video] \
            + (["-t", str(t1 - (t0 or 0))] if t1 else []) + ["-vf", vf, os.path.join(tmp, "%06d.png")]
        subprocess.run(cmd, check=True)
        files = sorted(glob.glob(os.path.join(tmp, "*.png")))
        if not files: sys.exit("ffmpeg produced no frames")
        for f in files:
            yield Image.open(f).convert("L" if fmt == "gray" else "RGB").tobytes()

def fps_of(ff, video):
    probe = [ff[0].replace("ffmpeg", "ffprobe")] + ff[1:-1] + [ff[-1].replace("ffmpeg", "ffprobe")] if len(ff) > 1 else [ff[0].replace("ffmpeg", "ffprobe")]
    try:
        out = subprocess.run(probe + ["-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate",
                                      "-of", "csv=p=0", video], capture_output=True, text=True).stdout.strip()
        n, d = out.split("/"); return float(n) / float(d)
    except Exception:
        return 30.0

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video"); ap.add_argument("out")
    ap.add_argument("--ffmpeg"); ap.add_argument("--from", dest="t0", type=float); ap.add_argument("--to", dest="t1", type=float)
    a = ap.parse_args(); os.makedirs(a.out, exist_ok=True); ff = ffmpeg_bin(a.ffmpeg)
    fps = fps_of(ff, a.video); base = a.t0 or 0.0

    # one decode pass at native fps (minimal ffmpeg builds have no fps filter); subsample in Python
    W, H = 142, 80; FW, FH = 160, 90; SW, SH = 284, 160
    fill_every = max(1, round(fps / 2)); thumb_every = max(1, round(fps / 10))
    prev = None; diffs = []; fill = []; thumbs = []; sheet_no = 0; n = 0

    def flush_sheet(final=False):
        nonlocal thumbs, sheet_no
        while len(thumbs) >= 60 or (final and thumbs):
            chunk, thumbs = thumbs[:60], thumbs[60:]
            sheet = Image.new("RGB", (6 * SW, 10 * (SH + 14)), "white"); dr = ImageDraw.Draw(sheet)
            for k, (t, im) in enumerate(chunk):
                x, y = (k % 6) * SW, (k // 6) * (SH + 14)
                sheet.paste(im, (x, y + 14)); dr.text((x + 3, y + 1), f"{t:.1f}s", fill="red")
            sheet.save(os.path.join(a.out, f"sheet_{sheet_no:02d}.png")); sheet_no += 1

    for raw in frames(ff, a.video, SW, SH, "rgb24", None, a.t0, a.t1):
        im = Image.frombytes("RGB", (SW, SH), raw); t = base + n / fps
        g = im.convert("L").resize((W, H)).tobytes()
        if prev is not None:
            diffs.append(sum(abs(x - y) for x, y in zip(g, prev)) / (W * H))
        prev = g
        if n % fill_every == 0:
            px = list(im.resize((FW, FH)).getdata()); q = {}
            for p_ in px:
                k = (p_[0] // 16, p_[1] // 16, p_[2] // 16); q[k] = q.get(k, 0) + 1
            bg = max(q, key=q.get); bgc = (bg[0] * 16 + 8, bg[1] * 16 + 8, bg[2] * 16 + 8)
            xs, ys, ink = [], [], 0
            for i, p_ in enumerate(px):
                if abs(p_[0] - bgc[0]) + abs(p_[1] - bgc[1]) + abs(p_[2] - bgc[2]) > 54:
                    ink += 1; xs.append(i % FW); ys.append(i // FW)
            box = ((max(xs) - min(xs) + 1) * (max(ys) - min(ys) + 1) / (FW * FH)) if xs else 0.0
            fill.append({"t": round(t, 1), "box": round(box, 2), "ink": round(ink / len(px), 3), "bg": "#%02X%02X%02X" % bgc})
        if n % thumb_every == 0:
            thumbs.append((t, im)); flush_sheet()
        n += 1
    flush_sheet(final=True)

    dur = n / fps
    # a cut = a big jump, or a spike far above the local motion that is not followed by the same motion
    def is_cut(i):
        d = diffs[i]
        if d > LIMITS["cut_diff"]: return True
        before = sorted(diffs[max(0, i - 6):i]) or [0]
        after = diffs[i + 1:i + 3] or [0]
        local = before[len(before) // 2]
        return d > 2.5 and d > 6 * max(local, 0.25) and max(after) < d / 2
    cuts = [0] + [i + 1 for i in range(len(diffs)) if is_cut(i)]
    merged = []
    for c in cuts:  # a transition over consecutive frames counts once
        if not merged or c - merged[-1] > 3: merged.append(c)
    bounds = merged + [n]
    shots = [{"start": round(base + bounds[i] / fps, 2), "end": round(base + bounds[i + 1] / fps, 2),
              "len": round((bounds[i + 1] - bounds[i]) / fps, 2)} for i in range(len(bounds) - 1)]
    stills, run = [], 0
    for i, d in enumerate(diffs + [99]):
        if d < LIMITS["still_diff"]: run += 1
        else:
            if run / fps >= 0.8: stills.append({"start": round(base + (i - run) / fps, 2), "len": round(run / fps, 2)})
            run = 0
    per_sec = [round(sum(diffs[int(s * fps):int((s + 1) * fps)]), 1) for s in range(int(dur))]
    low = [f for f in fill if f["box"] < LIMITS["min_fill"]]

    avg = sum(s["len"] for s in shots) / len(shots)
    end_t = base + dur
    body_stills = [s for s in stills if s["start"] + s["len"] < end_t - 0.2]  # the final logo hold is judged separately
    longest_still = max([s["len"] for s in body_stills], default=0)
    end_hold = next((s["len"] for s in stills if s["start"] + s["len"] >= end_t - 0.2), 0)
    runs, cur = [], None
    for f in fill:
        if f["box"] < LIMITS["min_fill"]:
            cur = cur or {"start": f["t"], "len": 0}; cur["len"] = round(f["t"] - cur["start"] + 0.5, 1)
        elif cur: runs.append(cur); cur = None
    if cur: runs.append(cur)
    longest_low = max([r["len"] for r in runs], default=0)
    checks = [
        ("Average shot length", f"{avg:.2f}s", LIMITS["avg_shot_s"][0] <= avg <= LIMITS["avg_shot_s"][1], f"{LIMITS['avg_shot_s'][0]}–{LIMITS['avg_shot_s'][1]}s"),
        ("Longest still run", f"{longest_still:.2f}s", longest_still <= LIMITS["max_still_s"], f"≤ {LIMITS['max_still_s']}s (chapter cards and the logo hold are allowed, list them)"),
        ("Longest low-fill run", f"{longest_low:.1f}s", longest_low <= LIMITS["max_low_fill_run_s"], f"≤ {LIMITS['max_low_fill_run_s']}s with content box < {LIMITS['min_fill']:.0%} (chapter cards excepted, list them)"),
        ("End logo hold", f"{end_hold:.1f}s", LIMITS["logo_hold_s"][0] <= end_hold <= LIMITS["logo_hold_s"][1], f"{LIMITS['logo_hold_s'][0]}–{LIMITS['logo_hold_s'][1]}s"),
    ]
    res = {"video": a.video, "fps": fps, "duration_s": round(dur, 2), "shots": shots, "stills": stills,
           "activity_per_s": per_sec, "low_fill_runs": runs, "fill_2fps": fill, "limits": LIMITS,
           "checks": [{"name": c[0], "value": c[1], "pass": c[2], "limit": c[3]} for c in checks]}
    json.dump(res, open(os.path.join(a.out, "metrics.json"), "w"), indent=1)
    md = [f"# Measure: {os.path.basename(a.video)}", "", f"{dur:.1f}s · {fps:g} fps · {len(shots)} shots", "",
          "| Check | Value | Limit | Result |", "|---|---|---|---|"]
    md += [f"| {c[0]} | {c[1]} | {c[3]} | {'PASS' if c[2] else 'FAIL'} |" for c in checks]
    md += ["", "## Shots", "| # | Start | End | Length |", "|---|---|---|---|"]
    md += [f"| {i + 1} | {s['start']} | {s['end']} | {s['len']}{' ⚠ long' if s['len'] > LIMITS['max_shot_s'] else ''} |" for i, s in enumerate(shots)]
    md += ["", "## Still runs ≥ 0.8 s", "| Start | Length |", "|---|---|"] + [f"| {s['start']} | {s['len']}{' ⚠' if s['len'] > LIMITS['max_still_s'] else ''} |" for s in stills]
    md += ["", "## Low-fill runs", "| Start | Length |", "|---|---|"] + [f"| {r['start']} | {r['len']}{' ⚠' if r['len'] > LIMITS['max_low_fill_run_s'] else ''} |" for r in runs]
    md += ["", "## Low-fill samples (content box < %d%%)" % (LIMITS["min_fill"] * 100), "| t | box | bg |", "|---|---|---|"] + [f"| {f['t']} | {f['box']:.0%} | {f['bg']} |" for f in low]
    open(os.path.join(a.out, "measure.md"), "w").write("\n".join(md) + "\n")
    print("\n".join(md[:8 + len(checks)]))

if __name__ == "__main__":
    main()
