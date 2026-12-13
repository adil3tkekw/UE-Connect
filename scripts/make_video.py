"""Build the UE Connect scenario walkthrough video (assets/walkthrough.mp4).

Run from the repo root with the venv in video_work/:
    py -3.14 -m venv video_work/venv
    video_work/venv/Scripts/python -m pip install piper-tts imageio-ffmpeg pillow numpy
    video_work/venv/Scripts/python -m piper.download_voices --download-dir video_work/voices en_US-ryan-high
    video_work/venv/Scripts/python scripts/make_video.py

Cloned-voice version (--clone): narration in a team member's own voice with F5-TTS,
from a ~10 s sample video_work/ref_voice.wav and its transcript video_work/ref_voice.txt.
Needs a CUDA PyTorch venv (video_work/clone_venv: torch torchaudio f5-tts soundfile
pillow imageio-ffmpeg) and ffmpeg.exe in video_work/bin. Every sentence is transcribed
back with Whisper and regenerated with a new seed if the words come out wrong.
    video_work/clone_venv/Scripts/python scripts/make_video.py --clone

Recorded version (--recorded FILE), used for the final video: a team member reads the
script in one take; it is transcribed with Whisper, kept continuous for natural flow,
lightly denoised, long pauses and repeated words are trimmed, and the picture cuts to
each screen just before its first words (ANCHORS).
    video_work/venv/Scripts/python -m pip install soundfile   (plus the packages above)
    video_work/venv/Scripts/python scripts/make_video.py --recorded video_work/rec/original.ogg
(the Whisper transcript is cached in video_work/rec/words_clean.json; without it, transformers + torch are needed)

Each scene's narration is synthesized separately, and the scene is
held on screen for exactly as long as its narration (plus short pauses).
Frames are drawn with Pillow from the exported final screens in assets/ and
piped to ffmpeg; audio is loudness-normalized (loudnorm) and muxed as AAC.
"""
import hashlib
import json
import os
import re
import subprocess
import sys
import wave

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORK = os.path.join(ROOT, "video_work")
ASSETS = os.path.join(ROOT, "assets")
OUT = os.path.join(ASSETS, "walkthrough.mp4")
POSTER = os.path.join(ASSETS, "walkthrough-poster.jpg")
VOICE = os.path.join(WORK, "voices", "en_US-ryan-high.onnx")

W, H, FPS = 1920, 1080, 30
BG = (75, 42, 123)            # #4B2A7B
LAVENDER = (205, 184, 240)
WHITE = (255, 255, 255)
LEAD, TAIL = 0.30, 0.45       # silence before / after each scene's narration (s)
SENT_GAP = 0.45               # pause between sentences (s)
LENGTH_SCALE = 1.30           # Piper speaking rate (higher = slower)
CLONE = "--clone" in sys.argv  # use the F5-TTS cloned voice instead of Piper
CLONE_SPEED = 0.92            # F5-TTS speaking rate (lower = slower)
MAX_PAUSE = 0.40              # longest pause allowed inside the cloned narration (s)
REF_WAV = os.path.join(WORK, "ref_voice.wav")
REF_TXT = os.path.join(WORK, "ref_voice.txt")
XFADE = 0.45                  # cross-fade into each scene (s)
NAMES = "Hriddhan (Ray) Gupta  ·  Adilet Sharshekeev  ·  Bakhrom Nasurullaev"
COURSE = "CS 350  ·  University of Evansville"

T1 = ("TASK 1", "Join an activity\nand connect")
T4 = ("TASK 4", "Post an activity and\ntrack who joins")

# kind, image/None, narration, caption, task, taps [(fraction, x, y)], focus (x, y) in screen px
SCENES = [
    dict(kind="title",
         say="Hi, we are the UE Connect team. UE Connect helps students find people to do things "
             "with on campus, without becoming another app that eats up their time."),
    dict(kind="scenario",
         say="Meet Jordan. Jordan is new on campus, wants to play basketball on Friday, and does not "
             "know anyone yet. We will follow our two primary tasks: first, joining an activity and "
             "connecting with people there, then posting an activity as an organizer."),
    dict(kind="screen", img="s-explore", task=T1, focus=(195, 420), taps=[(0.86, 195, 390)],
         cap="Explore: three tabs and one search bar",
         say="Jordan opens Explore. Only three tabs sit at the bottom, Explore, Create and Profile, so "
             "it is always clear where you are. The feed lists this week's activities with spots left, "
             "and one search bar finds activities and people."),
    dict(kind="screen", img="s-card", task=T1, focus=(195, 560), taps=[(0.86, 195, 704)],
         cap="The card opens in place, with one Join button",
         say="Jordan taps Basketball Night. The card opens in the feed and shows the place, time, "
             "skill level, who is going, and the spots left. One button says Join."),
    dict(kind="screen", img="s-going", task=T1, focus=(195, 570), taps=[(0.88, 332, 523)],
         cap="+ Connect next to every person",
         say="After joining, Jordan sees who else is going, and every person has a Connect button. "
             "In our first round only the host could be added, so now Connect is everywhere you see a person."),
    dict(kind="screen", img="s-sent", task=T1, focus=(195, 640), taps=[],
         cap="Request sent: Pending, with Undo",
         say="Jordan taps Connect next to Adilet, the host. A short message confirms it was sent, the "
             "button changes to Pending, and Undo is right there."),
    dict(kind="screen", img="s-notif", task=T1, focus=(195, 200), taps=[(0.88, 325, 805)],
         cap="Only useful notifications",
         say="Later, Jordan is notified that Adilet and Bakhrom accepted. Notifications are kept to "
             "useful events, because unwanted alerts were a reason to quit apps in our survey."),
    dict(kind="screen", img="s-profile", task=T1, focus=(195, 330), taps=[(0.92, 195, 785)],
         cap="New connections show on the profile",
         say="Jordan's profile now shows two connections and their interests. That completes task one: "
             "from browsing to real connections in a few taps."),
    dict(kind="screen", img="s-errors", task=T4, focus=(195, 330), taps=[(0.16, 195, 808)],
         cap="Clear errors under each missing field",
         say="Now Jordan wants to host a ping pong game, and taps Create. If a required field is left "
             "out, the form says exactly what to fix, right under that field."),
    dict(kind="screen", img="s-filled", task=T4, focus=(195, 400), taps=[(0.6, 152, 443), (0.9, 195, 808)],
         cap="An “Available spots” stepper replaces “People needed”",
         say="Jordan adds a title, a category, the date and time, and the place. Available spots uses "
             "a simple stepper, replacing the old field, people needed, which people found confusing."),
    dict(kind="screen", img="s-posted", task=T4, focus=(195, 260), taps=[(0.86, 195, 383)],
         cap="Live on Explore right away",
         say="Jordan posts it, and it is live on Explore right away, with a notification when someone joins."),
    dict(kind="screen", img="s-manage", task=T4, focus=(195, 360), taps=[(0.9, 103, 556)],
         cap="See who joined, chat, edit or cancel",
         say="From Manage activity, Jordan sees who joined, can connect with them, and can open the "
             "group chat. Edit and Cancel sit at the bottom."),
    dict(kind="screen", img="s-discard", task=T4, focus=(195, 600), taps=[],
         cap="Edits say who is notified; leaving asks first",
         say="If plans change, Jordan can edit, and a banner says who will be notified on save. Backing "
             "out with unsaved changes asks first, and nothing is sent to people who joined."),
    dict(kind="screen", img="s-cancel", task=T4, focus=(195, 330), taps=[],
         cap="Shows who will be told before cancelling",
         say="And if the game is cancelled, the app shows exactly who will get a notice, before anything happens."),
    dict(kind="wrap",
         say="Across both tasks, the design stays simple: three tabs, one main action per screen, and a "
             "clear message before every change. That keeps students connecting with people and spending "
             "time at the activity, not in the app."),
    dict(kind="closing", say="Thanks for watching."),
]
MIN_DUR = {"title": 4.0, "closing": 4.0}


def ffmpeg_exe():
    import imageio_ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()


# ---------------------------------------------------------------- audio
def synth(voice, text, path):
    """Synthesize one scene: sentences joined with short natural pauses."""
    from piper import SynthesisConfig
    cfg = SynthesisConfig(length_scale=LENGTH_SCALE, noise_scale=0.667, noise_w_scale=0.8)
    sr = voice.config.sample_rate
    gap = np.zeros(int(SENT_GAP * sr), np.int16)
    parts = []
    for chunk in voice.synthesize(text, syn_config=cfg):
        a = chunk.audio_int16_array
        # trim the model's own leading/trailing silence so our gaps are consistent
        nz = np.nonzero(np.abs(a) > 300)[0]
        if len(nz):
            a = a[max(0, nz[0] - int(0.03 * sr)): nz[-1] + int(0.08 * sr)]
        if parts:
            parts.append(gap)
        parts.append(a)
    audio = np.concatenate(parts)
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes(audio.tobytes())


def load_clone():
    os.environ["PATH"] = os.path.join(WORK, "bin") + os.pathsep + os.environ["PATH"]
    import soundfile as sf
    import torch
    import torchaudio

    def _load(path, *a, **k):          # torchaudio's torchcodec backend needs FFmpeg DLLs; use soundfile
        d, sr = sf.read(str(path), dtype="float32", always_2d=True)
        return torch.from_numpy(d.T.copy()), sr
    torchaudio.load = _load
    from f5_tts.api import F5TTS
    return F5TTS(device="cuda" if torch.cuda.is_available() else "cpu")


def _words(t):
    return re.sub(r"[^a-z0-9 ]", " ", t.lower().replace("'", "")).split()


def word_error(ref, hyp):
    r, h = _words(ref), _words(hyp)
    d = list(range(len(h) + 1))
    for i in range(1, len(r) + 1):
        prev, d[0] = d[0], i
        for j in range(1, len(h) + 1):
            prev, d[j] = d[j], min(d[j] + 1, d[j - 1] + 1, prev + (r[i - 1] != h[j - 1]))
    return d[len(h)] / max(1, len(r))


def shorten_pauses(wav, sr, thresh=0.01):
    """Cut any silence inside a sentence down to MAX_PAUSE (keeps the edges of each gap)."""
    quiet = np.convolve(np.abs(wav) < thresh, np.ones(int(0.01 * sr)) / int(0.01 * sr), "same") > 0.99
    out, i, n = [], 0, len(wav)
    keep = int(MAX_PAUSE * sr)
    while i < n:
        if quiet[i]:
            j = i
            while j < n and quiet[j]:
                j += 1
            if j - i > keep:
                out.append(wav[i:i + keep // 2]); out.append(wav[j - keep // 2:j])
            else:
                out.append(wav[i:j])
            i = j
        else:
            j = i
            while j < n and not quiet[j]:
                j += 1
            out.append(wav[i:j]); i = j
    return np.concatenate(out) if out else wav


def synth_clone(tts, text, path, tries=4):
    """One pass per scene, so the model keeps the natural flow and breaths between sentences."""
    import soundfile as sf
    ref_text = open(REF_TXT, encoding="utf-8").read().strip()
    tmp = os.path.join(WORK, "_check.wav")
    # "U-E" makes the model say the letters quickly, without a gap before "Connect"
    spoken = text.strip().replace("UE Connect", "U-E Connect")
    best = None
    for seed in range(tries):
        wav, sr, _ = tts.infer(REF_WAV, ref_text, spoken, speed=CLONE_SPEED, seed=seed,
                               show_info=lambda *a, **k: None)
        sf.write(tmp, wav, sr)
        heard = tts.transcribe(tmp, language="english")
        err = word_error(text, heard)
        if best is None or err < best[0]:
            best = (err, wav, heard)
        if err <= 0.06:
            break
    err, wav, heard = best
    flag = "" if err <= 0.06 else "   <-- CHECK"
    print(f"    [{err:.2f}] {text}" + (f"\n           heard: {heard.strip()}" if err > 0 else "") + flag, flush=True)
    # trim only the very start and end, with short fades (no hard cuts)
    nz = np.nonzero(np.abs(wav) > 0.01)[0]
    if len(nz):
        wav = wav[max(0, nz[0] - int(0.06 * sr)): nz[-1] + int(0.15 * sr)]
    wav = shorten_pauses(wav, sr).astype(np.float32)
    fi, fo = int(0.02 * sr), int(0.08 * sr)
    wav[:fi] *= np.linspace(0, 1, fi); wav[-fo:] *= np.linspace(1, 0, fo)
    audio = (np.clip(wav, -1, 1) * 32767).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes(audio.tobytes())


def room_tone(n, sr, clips, seed=0):
    """Faint, steady background noise matched to the voice clips' own noise floor, so
    the gaps between scenes never drop to digital silence (which sounds spliced)."""
    hop = int(0.02 * sr)
    levels = []
    for a, _ in clips:
        f = a[: len(a) // hop * hop].astype(np.float32).reshape(-1, hop) / 32768
        levels.extend(np.sqrt((f ** 2).mean(1)))
    floor = float(np.percentile(levels, 8))
    level = min(max(floor, 10 ** (-64 / 20)), 10 ** (-52 / 20))
    rng = np.random.default_rng(seed)
    spec = np.fft.rfft(rng.standard_normal(n))
    freqs = np.fft.rfftfreq(n, 1 / sr)
    shape = 1 / np.sqrt(np.maximum(freqs, 40))       # pink-ish
    shape[freqs > 7000] *= 0.3                        # soften the hiss
    noise = np.fft.irfft(spec * shape, n)
    noise *= level / np.sqrt((noise ** 2).mean())
    return noise, floor


def build_audio():
    folder = os.path.join(WORK, "audio_clone" if CLONE else "audio")
    os.makedirs(folder, exist_ok=True)
    voice = None
    clips = []
    for i, s in enumerate(SCENES):
        if CLONE:
            ref = open(REF_TXT, encoding="utf-8").read() + open(REF_WAV, "rb").read().hex()[:4000]
            key = hashlib.sha1(f"{s['say']}|{CLONE_SPEED}|{MAX_PAUSE}|v3|{ref}".encode()).hexdigest()[:10]
        else:
            key = hashlib.sha1(f"{s['say']}|{LENGTH_SCALE}|{SENT_GAP}".encode()).hexdigest()[:10]
        path = os.path.join(folder, f"{i:02d}_{key}.wav")
        if not os.path.exists(path):
            if voice is None:
                if CLONE:
                    voice = load_clone()
                else:
                    from piper import PiperVoice
                    voice = PiperVoice.load(VOICE)
            print(f"  scene {i}:", flush=True)
            (synth_clone if CLONE else synth)(voice, s["say"], path)
        with wave.open(path) as w:
            sr = w.getframerate()
            clips.append((np.frombuffer(w.readframes(w.getnframes()), np.int16), sr))
    sr = clips[0][1]
    durs, track = [], []
    for s, (a, _) in zip(SCENES, clips):
        d = LEAD + len(a) / sr + TAIL
        d = max(d, MIN_DUR.get(s["kind"], 0))
        d = round(d * FPS) / FPS                      # whole frames, so audio and video stay in sync
        seg = np.zeros(int(round(d * sr)), np.int16)
        start = int(LEAD * sr)
        seg[start:start + len(a)] = a[: len(seg) - start]
        durs.append(d); track.append(seg)
    full = np.concatenate(track)
    if CLONE:
        noise, floor = room_tone(len(full), sr, clips)
        full = np.clip(full.astype(np.float32) + noise * 32767, -32768, 32767).astype(np.int16)
        print(f"room tone at {20 * np.log10(np.sqrt((noise ** 2).mean())):.0f} dBFS "
              f"(voice clips' noise floor {20 * np.log10(max(floor, 1e-9)):.0f} dBFS)")
    path = os.path.join(WORK, "narration.wav")
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes(full.tobytes())
    words = sum(len(s["say"].split()) for s in SCENES)
    speech = sum(len(a) / sr for a, _ in clips)
    print(f"narration: {words} words, {speech:.1f}s speech, {words / speech * 60:.0f} wpm, video {sum(durs):.1f}s")
    return durs, path


# ---------------------------------------------------------------- drawing
FONT_DIR = "C:/Windows/Fonts"


def font(size, weight="regular"):
    name = {"regular": "segoeui.ttf", "bold": "segoeuib.ttf", "semibold": "seguisb.ttf",
            "light": "segoeuil.ttf"}[weight]
    for p in (os.path.join(FONT_DIR, name), "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default(size)


def background():
    """Dark purple with a soft lighter glow in the middle."""
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((x - W / 2) / (W * 0.6)) ** 2 + ((y - H * 0.45) / (H * 0.75)) ** 2)
    glow = np.clip(1 - r, 0, 1)[..., None] ** 1.6
    base = np.array(BG, np.float32)
    img = base * (0.82 + 0.3 * glow)
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))


def center_text(d, y, text, f, fill=WHITE, spacing=10):
    bb = d.multiline_textbbox((0, 0), text, font=f, align="center", spacing=spacing)
    d.multiline_text(((W - (bb[2] - bb[0])) / 2 - bb[0], y), text, font=f, fill=fill,
                     align="center", spacing=spacing)
    return y + bb[3]          # bottom of the drawn text


SCREEN_SCALE = 1.04
SW, SH = round(390 * SCREEN_SCALE), round(844 * SCREEN_SCALE)
BEZEL = 13
PW, PH = SW + 2 * BEZEL, SH + 2 * BEZEL
PX, PY = (W - PW) // 2, 34


def rounded_mask(size, radius):
    m = Image.new("L", size, 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, size[0] - 1, size[1] - 1), radius, fill=255)
    return m


def phone(img_name):
    scr = Image.open(os.path.join(ASSETS, img_name + ".jpg")).convert("RGB").resize((SW, SH), Image.LANCZOS)
    ph = Image.new("RGBA", (PW, PH), (0, 0, 0, 0))
    ImageDraw.Draw(ph).rounded_rectangle((0, 0, PW - 1, PH - 1), 58, fill=(24, 16, 38, 255))
    ph.paste(scr, (BEZEL, BEZEL), rounded_mask((SW, SH), 46))
    return ph


def caption_layer(base, text):
    d = ImageDraw.Draw(base)
    f = font(38, "semibold")
    bb = d.textbbox((0, 0), text, font=f)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    assert tw < W - 200, f"caption too wide: {text}"
    x0, y0 = (W - tw) / 2 - 34, 978
    d.rounded_rectangle((x0, y0, x0 + tw + 68, y0 + 74), 37, fill=(28, 16, 46))
    d.text(((W - tw) / 2 - bb[0], y0 + (74 - th) / 2 - bb[1]), text, font=f, fill=WHITE)


def scene_base(s, idx_in_task, n_in_task):
    """Everything in a scene that the camera push-in applies to (no caption)."""
    img = BGIMG.copy()
    d = ImageDraw.Draw(img)
    k = s["kind"]
    if k == "screen":
        shadow = Image.new("RGBA", (PW + 120, PH + 120), (0, 0, 0, 0))
        ImageDraw.Draw(shadow).rounded_rectangle((60, 70, PW + 60, PH + 60), 58, fill=(10, 4, 20, 150))
        shadow = shadow.filter(ImageFilter.GaussianBlur(26))
        img.paste(shadow, (PX - 60, PY - 60), shadow)
        ph = phone(s["img"])
        img.paste(ph, (PX, PY), ph)
        tag, title = s["task"]
        right = PX - 90
        for y, text, f, fill in ((300, tag, font(30, "bold"), LAVENDER),
                                 (348, title, font(50, "bold"), WHITE)):
            bb = d.multiline_textbbox((0, 0), text, font=f, align="right", spacing=8)
            d.multiline_text((right - bb[2], y), text, font=f, fill=fill, align="right", spacing=8)
        step = f"Step {idx_in_task} of {n_in_task}"
        f = font(30)
        bb = d.textbbox((0, 0), step, font=f)
        d.text((right - bb[2], 500), step, font=f, fill=LAVENDER)
        # progress dots
        for j in range(n_in_task):
            cx = right - (n_in_task - 1 - j) * 30 - 8
            fill = WHITE if j < idx_in_task else (120, 92, 165)
            d.ellipse((cx - 8, 556, cx + 8, 572), fill=fill)
    elif k == "title":
        y = center_text(d, 300, "UE Connect", font(150, "bold"))
        y = center_text(d, y + 34, "Find people for campus activities", font(56, "semibold"), LAVENDER)
        d.line((W / 2 - 160, y + 60, W / 2 + 160, y + 60), fill=(150, 120, 200), width=3)
        y = center_text(d, y + 110, NAMES, font(40))
        center_text(d, y + 26, COURSE, font(36), LAVENDER)
    elif k == "scenario":
        y = center_text(d, 200, "THE SCENARIO", font(34, "bold"), LAVENDER)
        y = center_text(d, y + 24, f"Meet {PERSONA}", font(104, "bold"))
        y = center_text(d, y + 36, "New on campus, wants to play basketball on Friday,\nand does not know anyone yet.",
                        font(46), WHITE, spacing=14)
        boxes = [("TASK 1", "Join an activity and connect"), ("TASK 4", "Post an activity and track who joins")]
        bw, bh, gap = 760, 170, 60
        x = (W - 2 * bw - gap) / 2
        for tag, txt in boxes:
            d.rounded_rectangle((x, y + 80, x + bw, y + 80 + bh), 28, fill=(98, 64, 150))
            d.text((x + 44, y + 112), tag, font=font(30, "bold"), fill=LAVENDER)
            f = font(40, "semibold")
            assert d.textbbox((0, 0), txt, font=f)[2] < bw - 88, txt
            d.text((x + 44, y + 160), txt, font=f, fill=WHITE)
            x += bw + gap
    elif k == "wrap":
        y = center_text(d, 230, "ACROSS BOTH TASKS", font(34, "bold"), LAVENDER)
        y = center_text(d, y + 24, "Simple by design", font(100, "bold"))
        items = ["Three tabs: Explore, Create, Profile", "One main action per screen",
                 "A clear message before every change"]
        f = font(48, "semibold")
        widths = [d.textbbox((0, 0), t, font=f)[2] for t in items]
        x = (W - max(widths)) / 2 + 30
        y += 70
        for t in items:
            d.ellipse((x - 52, y + 20, x - 28, y + 44), fill=LAVENDER)
            d.text((x, y), t, font=f, fill=WHITE)
            y += 96
    elif k == "closing":
        y = center_text(d, 320, "Thanks for watching", font(110, "bold"))
        y = center_text(d, y + 34, "UE Connect  ·  find people for campus activities", font(48, "semibold"), LAVENDER)
        y = center_text(d, y + 90, NAMES, font(40))
        center_text(d, y + 26, COURSE, font(36), LAVENDER)
    return img


def tap_patch(p):
    """Ripple at progress p in [0, 1): ring grows and fades, dot fades."""
    S = 140
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = S / 2
    r = 20 + 42 * p
    a = int(230 * (1 - p))
    d.ellipse((c - r, c - r, c + r, c + r), outline=(255, 255, 255, a), width=5)
    dot = 24
    da = int(150 * max(0.0, 1 - p * 1.3))
    d.ellipse((c - dot, c - dot, c + dot, c + dot), fill=(255, 214, 90, da))
    return im


def ease(t):
    return t * t * (3 - 2 * t)


def render_frame(base, s, t, dur):
    """Camera push-in toward the focus point, then tap ripples, then caption."""
    zoom = 1.0
    fx, fy = W / 2, H / 2
    if s["kind"] == "screen":
        zoom = 1.0 + 0.055 * ease(min(1.0, t / dur))
        fx = PX + BEZEL + s["focus"][0] * SCREEN_SCALE
        fy = PY + BEZEL + s["focus"][1] * SCREEN_SCALE
    else:
        zoom = 1.0 + 0.02 * ease(min(1.0, t / dur))
    if zoom != 1.0:
        # output pixel (u, v) samples input at f + (u - f) / zoom
        a = 1 / zoom
        frame = base.transform((W, H), Image.AFFINE, (a, 0, fx - fx * a, 0, a, fy - fy * a), Image.BILINEAR)
    else:
        frame = base.copy()

    def to_canvas(x, y):
        X = PX + BEZEL + x * SCREEN_SCALE
        Y = PY + BEZEL + y * SCREEN_SCALE
        return fx + (X - fx) * zoom, fy + (Y - fy) * zoom

    for frac, x, y in s.get("taps", []):
        p = (t - frac * dur) / 0.7
        if 0 <= p < 1:
            X, Y = to_canvas(x, y)
            patch = tap_patch(p)
            frame.paste(patch, (int(X - 70), int(Y - 70)), patch)
    if s.get("cap"):
        caption_layer(frame, s["cap"])
    return frame


def build_video(durs, audio_path):
    ff = ffmpeg_exe()
    silent = os.path.join(WORK, "video_only.mp4")
    cmd = [ff, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "22",
           "-maxrate", "1600k", "-bufsize", "3200k", "-pix_fmt", "yuv420p", "-movflags", "+faststart", silent]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    screens = [s for s in SCENES if s["kind"] == "screen"]
    prev_last = None
    total = sum(round(d * FPS) for d in durs)
    done = 0
    for s, dur in zip(SCENES, durs):
        if s["kind"] == "screen":
            group = [x for x in screens if x["task"] == s["task"]]
            base = scene_base(s, group.index(s) + 1, len(group))
        else:
            base = scene_base(s, 0, 0)
        if s["kind"] == "title":
            base.convert("RGB").save(POSTER, quality=88)
        n = round(dur * FPS)
        for i in range(n):
            t = i / FPS
            fr = render_frame(base, s, t, dur)
            if prev_last is not None and t < XFADE:
                fr = Image.blend(prev_last, fr, ease(t / XFADE))
            if i == n - 1:
                prev_last = fr
            proc.stdin.write(fr.tobytes())
            done += 1
        print(f"  {done}/{total} frames", end="\r", flush=True)
    proc.stdin.close()
    if proc.wait():
        sys.exit("ffmpeg video encode failed")
    print()
    tmp = os.path.join(WORK, "walkthrough_tmp.mp4")
    cmd = [ff, "-y", "-loglevel", "error", "-i", silent, "-i", audio_path, "-map", "0:v", "-map", "1:a",
           "-c:v", "copy", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000", "-ar", "48000",
           "-ac", "2", "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart", tmp]
    subprocess.run(cmd, check=True)
    os.replace(tmp, OUT)          # write next to the work files first, in case OUT is open in a player
    print(f"wrote {OUT} ({os.path.getsize(OUT) / 1e6:.1f} MB), poster {POSTER}")


# ---------------------------------------------------------------- recorded narration (--recorded FILE)
RECORDED = sys.argv[sys.argv.index("--recorded") + 1] if "--recorded" in sys.argv else None
PERSONA = "Chris" if RECORDED else "Jordan"
# first words of each scene (from scene 1 on) as spoken in the recording
ANCHORS = ["meet chris", "he opens", "jordan taps basketball", "after joining", "he taps connect",
           "he is notified", "the profile now", "now chris wants", "he has a title", "he posts it",
           "from manage activity", "if plans change", "and if the game", "across both tasks",
           "thanks for watching"]
REC_MAX_PAUSE = 0.55          # longer pauses in the recording are shortened to this (s)
REC_LEAD, REC_TAIL = 0.5, 0.8  # room tone before the first word / after the last word (s)


def transcribe_words(wav16k_path, cache):
    if os.path.exists(cache):
        return json.load(open(cache))
    import soundfile as sf
    import torch
    from transformers import pipeline
    a, sr = sf.read(wav16k_path, dtype="float32")
    pipe = pipeline("automatic-speech-recognition", model="openai/whisper-large-v3-turbo",
                    torch_dtype=torch.float16, device="cuda" if torch.cuda.is_available() else "cpu")
    out = pipe({"raw": a, "sampling_rate": sr}, chunk_length_s=30, batch_size=1,
               return_timestamps="word", generate_kwargs={"language": "english"})
    words = [dict(w=c["text"].strip(), s=c["timestamp"][0], e=c["timestamp"][1]) for c in out["chunks"]]
    json.dump(words, open(cache, "w"), indent=0)
    return words


def build_recorded_audio():
    """Keep the recording continuous (natural flow); only shorten long pauses and cut the
    picture at the start of each scene's first words."""
    import soundfile as sf
    ff = ffmpeg_exe()
    rec = os.path.join(WORK, "rec")
    os.makedirs(rec, exist_ok=True)
    clean = os.path.join(rec, "clean.wav")
    # light cleanup: rumble filter + gentle FFT denoise (keeps the room sound, just quieter)
    subprocess.run([ff, "-y", "-loglevel", "error", "-i", RECORDED, "-ac", "1", "-ar", "48000",
                    "-af", "highpass=f=75,afftdn=nr=10:nf=-50:tn=1", clean], check=True)
    w16 = os.path.join(rec, "clean16k.wav")
    subprocess.run([ff, "-y", "-loglevel", "error", "-i", clean, "-ar", "16000", w16], check=True)
    words = transcribe_words(w16, os.path.join(rec, "words_clean.json"))
    a, sr = sf.read(clean, dtype="float32")

    # scene starts (original time): find each anchor in order
    norm = [" ".join(_words(w["w"])) for w in words]
    starts, k = [], 0
    for anc in ANCHORS:
        n = len(anc.split())
        while k < len(words):
            if " ".join(x for x in norm[k:k + n] if x).startswith(anc) or \
               " ".join(_words(" ".join(norm[k:k + n]))) == anc:
                break
            k += 1
        if k >= len(words):
            sys.exit(f"could not find '{anc}' in the recording")
        prev_end = words[k - 1]["e"] if k else 0.0
        st = words[k]["s"]
        starts.append((prev_end, st))
        k += 1

    # pauses: 20 ms frames well below speech level
    hop = int(0.02 * sr)
    nfr = len(a) // hop
    e = np.sqrt((a[:nfr * hop].reshape(nfr, hop) ** 2).mean(1))
    floor = np.percentile(e, 10)
    quiet = e < max(floor * 3, 10 ** (-48 / 20))
    first = words[0]["s"]; last = words[-1]["e"]
    keep = []                                      # kept (start, end) intervals of the original
    t = max(0.0, first - 0.15)
    i = int(t / 0.02)
    end_all = min(len(a) / sr, last + 0.35)
    while i * 0.02 < end_all:
        if quiet[i]:
            j = i
            while j < nfr and quiet[j]:
                j += 1
            if (j - i) * 0.02 > REC_MAX_PAUSE:
                half = REC_MAX_PAUSE / 2
                keep.append((t, i * 0.02 + half)); t = j * 0.02 - half
            i = j
        else:
            i += 1
    keep.append((t, end_all))

    # stumbles: a word said twice in a row ("later later") -> drop the first one
    same = lambda x, y: x == y or {x, y} <= {"1", "one"}
    for j in range(len(words) - 1):
        x, y = " ".join(_words(words[j]["w"])), " ".join(_words(words[j + 1]["w"]))
        if x and same(x, y) and x not in ("that", "had") and not words[j]["w"].endswith((".", "?", "!", ",")):
            c0, c1 = words[j]["s"], words[j + 1]["s"]
            print(f"  removed repeated word '{words[j]['w']}' at {c0:.1f}s")
            out = []
            for s0, s1 in keep:
                if s1 <= c0 or s0 >= c1:
                    out.append((s0, s1))
                else:
                    if s0 < c0: out.append((s0, c0))
                    if s1 > c1: out.append((c1, s1))
            keep = out

    def new_time(x):
        acc = 0.0
        for s0, s1 in keep:
            if x <= s1:
                return acc + max(0.0, x - s0)
            acc += s1 - s0
        return acc

    # room tone: the quietest 1 s of the cleaned recording, looped with cross-fades
    win = int(1.0 * sr)
    best = min(range(0, len(a) - win, hop * 5), key=lambda p: float((a[p:p + win] ** 2).mean()))
    tone1 = a[best:best + win].copy()

    def tone(seconds):
        n = int(seconds * sr); fade = int(0.1 * sr); out = np.zeros(n + fade, np.float32); p = 0
        ramp = np.linspace(0, 1, fade, dtype=np.float32)
        while p < n:
            piece = tone1.copy(); piece[:fade] *= ramp; piece[-fade:] *= ramp[::-1]
            m = min(len(piece), len(out) - p); out[p:p + m] += piece[:m]; p += len(piece) - fade
        return out[:n]

    xf = int(0.012 * sr)
    pieces = [tone(REC_LEAD)]
    for s0, s1 in keep:
        seg = a[int(s0 * sr):int(s1 * sr)].copy()
        if len(seg) > 2 * xf:
            seg[:xf] *= np.linspace(0, 1, xf); seg[-xf:] *= np.linspace(1, 0, xf)
            # fill the tiny fade dips with room tone so joins are seamless
            seg[:xf] += tone1[:xf] * np.linspace(1, 0, xf); seg[-xf:] += tone1[:xf] * np.linspace(0, 1, xf)
        pieces.append(seg)
    pieces.append(tone(REC_TAIL))
    speech = np.concatenate(pieces)

    # cut the picture in the quietest moment just before each scene's first word
    cuts = []
    for prev_end, st in starts:
        lo, hi = new_time(prev_end) + REC_LEAD, new_time(st) + REC_LEAD
        if hi - lo > 0.1:
            c = max(lo, hi - 0.25)
        else:
            c = hi - 0.05
        cuts.append(c)
    frames = [0] + [round(c * FPS) for c in cuts] + [round(len(speech) / sr * FPS)]
    durs = [(frames[j + 1] - frames[j]) / FPS for j in range(len(frames) - 1)]
    durs[-1] = max(durs[-1], MIN_DUR["closing"])   # closing card, padded with room tone
    total = int(round(sum(durs) * sr))
    track = np.concatenate([speech, tone(total / sr)])[:total]
    path = os.path.join(WORK, "narration_recorded.wav")
    sf.write(path, track, sr, subtype="PCM_16")
    for sc, d in zip(SCENES, durs):
        print(f"  {sc['kind']:9s} {sc.get('img') or '':10s} {d:5.1f}s")
    print(f"recorded narration: {len(a) / sr:.1f}s raw -> {len(speech) / sr:.1f}s after pause trims, video {sum(durs):.1f}s")
    return durs, path


if __name__ == "__main__":
    durs, audio = build_recorded_audio() if RECORDED else build_audio()
    with open(os.path.join(WORK, "timings.json"), "w") as f:
        json.dump([{"kind": s["kind"], "img": s.get("img"), "dur": d} for s, d in zip(SCENES, durs)], f, indent=1)
    if "--audio-only" in sys.argv:
        sys.exit()
    BGIMG = background()
    if "--preview" in sys.argv:          # one still per scene, for checking layout
        os.makedirs(os.path.join(WORK, "preview"), exist_ok=True)
        screens = [s for s in SCENES if s["kind"] == "screen"]
        for i, (s, d) in enumerate(zip(SCENES, durs)):
            g = [x for x in screens if x.get("task") == s.get("task")] if s["kind"] == "screen" else []
            base = scene_base(s, g.index(s) + 1 if g else 0, len(g))
            render_frame(base, s, d * 0.6, d).save(os.path.join(WORK, "preview", f"{i:02d}.jpg"), quality=85)
        sys.exit()
    build_video(durs, audio)
