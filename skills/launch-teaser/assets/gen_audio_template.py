"""Synthesize two example teaser beds: warm, confident, major-key — NOT thriller/horror scoring.

Pure numpy, no samples, fully rights-clean. 44.1kHz 16-bit stereo WAVs.

Design note (2026-07-08 rewrite): the original version used horror-trailer devices —
pitch-bent sub-bass "BRAAAM" hits, a noise-based tension riser, metallic clock ticks, and
near-total-silence dips before reveals, over bare open fifths that never resolve to a major
third. All of that reads as dread, not premium-launch confidence. The primitives below build
instead on a warm vi-IV-I-V progression (Am-F-C-G, the "sensitive pop" progression used in
countless uplifting launch/documentary scores) with rounded bass notes, bright plucky chord
stabs, an airy shaker instead of a clock tick, and a smooth ascending "swell" for reveal
moments instead of a tension riser. Master envelopes never dip below ~0.55 and never use a
true silence gap except the final outro fade.
"""
from __future__ import annotations

import wave
from pathlib import Path

import numpy as np

SR = 44100
OUT = Path("public/audio")  # run from the Remotion project root
OUT.mkdir(parents=True, exist_ok=True)
rng = np.random.default_rng(7)

# A warm four-chord loop (vi-IV-I-V in C major). Triads in a mid register (not sub-bass-heavy),
# plus "_hi" variants an octave up for brightening reveal/resolution moments.
CHORDS = {
    "C": [261.63, 329.63, 392.00],
    "G": [196.00, 246.94, 293.66],
    "Am": [220.00, 261.63, 329.63],
    "F": [174.61, 220.00, 261.63],
    "Am_hi": [440.00, 523.25, 659.26],
    "C_hi": [523.25, 659.26, 783.99],
}
BASS = {"C": 130.81, "G": 98.00, "Am": 110.00, "F": 87.31}


def t_axis(dur: float) -> np.ndarray:
    return np.arange(int(dur * SR)) / SR


def add(buf: np.ndarray, sig: np.ndarray, at: float) -> None:
    i = int(at * SR)
    j = min(len(buf), i + len(sig))
    if i < len(buf):
        buf[i:j] += sig[: j - i]


def sine(freq: float, dur: float, amp: float = 1.0) -> np.ndarray:
    t = t_axis(dur)
    return amp * np.sin(2 * np.pi * freq * t)


def bass_note(freq: float, dur: float, amp: float = 0.3) -> np.ndarray:
    """Warm rounded bass note: soft attack, natural decay. No pitch-bend, no horror thump."""
    t = t_axis(dur)
    sig = np.sin(2 * np.pi * freq * t) + 0.25 * np.sin(2 * np.pi * freq * 2 * t)
    attack = 0.04
    env = np.minimum(1, t / attack) * np.exp(-t * 1.4)
    return amp * env * sig


def chord_stab(freqs: list[float], dur: float = 0.5, amp: float = 0.15) -> np.ndarray:
    """Bright plucky chord hit for rhythmic momentum. Gentle decay, no dread."""
    t = t_axis(dur)
    sig = np.zeros_like(t)
    for f0 in freqs:
        sig += np.sin(2 * np.pi * f0 * t) + 0.2 * np.sin(2 * np.pi * f0 * 2 * t)
    sig /= len(freqs)
    env = np.exp(-t * 5.5)
    return amp * env * sig


def shaker(amp: float = 0.045) -> np.ndarray:
    """Soft rhythmic accent: airy, not metallic. Replaces the old clock-tick sound."""
    n = int(0.03 * SR)
    noise = rng.standard_normal(n)
    t = np.arange(n) / SR
    env = np.exp(-t * 220)
    return amp * env * noise


def swell(freqs: list[float], dur: float, amp: float = 0.16) -> np.ndarray:
    """Bright ascending chord swell for a reveal beat: an 'aha', not a jump-scare riser."""
    t = t_axis(dur)
    sig = np.zeros_like(t)
    for f0 in freqs:
        sig += np.sin(2 * np.pi * f0 * t) + 0.4 * np.sin(2 * np.pi * f0 * 2 * t)
    sig /= len(freqs)
    env = (t / dur) ** 1.3
    return amp * env * sig


def pluck(freq: float, dur: float = 0.9, amp: float = 0.2) -> np.ndarray:
    t = t_axis(dur)
    env = np.exp(-t * 6)
    return amp * env * (np.sin(2 * np.pi * freq * t) + 0.35 * np.sin(2 * np.pi * freq * 2 * t))


def pad(freqs: list[float], dur: float, amp: float, attack: float = 2.0, release: float = 2.0) -> np.ndarray:
    t = t_axis(dur)
    sig = np.zeros_like(t)
    for f0 in freqs:
        sig += np.sin(2 * np.pi * f0 * t) + 0.5 * np.sin(2 * np.pi * (f0 * 1.005) * t)
    sig /= len(freqs) * 1.5
    env = np.minimum(1, t / max(attack, 1e-3)) * np.minimum(1, (dur - t) / max(release, 1e-3))
    k = int(SR * 0.0009)
    if k > 1:
        kern = np.ones(k) / k
        sig = np.convolve(sig, kern, mode="same")
    return amp * env * sig


def crackle(dur: float, amp: float = 0.035, density: float = 18) -> np.ndarray:
    n = int(dur * SR)
    sig = np.zeros(n)
    events = rng.integers(0, n, int(density * dur))
    sig[events] = rng.standard_normal(len(events))
    k = int(SR * 0.0006)
    kern = np.ones(k) / k
    return amp * np.convolve(sig, kern, mode="same")[:n]


def envelope_master(buf: np.ndarray, points: list[tuple[float, float]]) -> np.ndarray:
    xs = np.array([p[0] for p in points]) * SR
    ys = np.array([p[1] for p in points])
    env = np.interp(np.arange(len(buf)), xs, ys)
    return buf * env


def write_wav(path: Path, buf: np.ndarray) -> None:
    peak = np.max(np.abs(buf)) or 1
    buf = np.tanh(buf / peak * 1.4) * 0.72  # soft limit, ~-3 dBFS
    pcm = (buf * 32767).astype(np.int16)
    stereo = np.repeat(pcm[:, None], 2, axis=1)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(stereo.tobytes())
    print("wrote", path.name, round(len(buf) / SR, 2), "s")


def _walk_progression(buf: np.ndarray, seq: list[str], t0: float, t_end: float, bar: float,
                       bass_amp: float, pad_amp: float, stab: bool, stab_amp: float = 0.11) -> None:
    """Loop a chord sequence, one chord per bar, from t0 up to (not including) t_end."""
    i = 0
    tt = t0
    while tt < t_end:
        name = seq[i % len(seq)]
        dur = min(bar, t_end - tt)
        add(buf, bass_note(BASS[name], dur, bass_amp), tt)
        add(buf, pad(CHORDS[name], dur, pad_amp, attack=0.3, release=0.4), tt)
        if stab:
            add(buf, chord_stab(CHORDS[name], 0.5, stab_amp), tt)
        tt += bar
        i += 1


def dark_bed() -> None:
    DUR = 44.2
    beat = 60 / 98
    bar = beat * 4
    buf = np.zeros(int(DUR * SR))

    # 0-4.9 cold open: sparse warm pad, soft shaker pulse. No dread, no silence.
    add(buf, pad(CHORDS["Am"], 4.9, 0.08, attack=1.8, release=0.6), 0)
    add(buf, bass_note(BASS["Am"], 4.9, 0.16), 0)
    tt = 0.3
    while tt < 4.6:
        add(buf, shaker(0.05), tt)
        tt += beat

    # 4.9-13.4 first reveal: walking progression, gentle rhythmic stabs
    _walk_progression(buf, ["Am", "F", "C", "G"], 4.9, 13.4, bar, 0.24, 0.10, stab=True, stab_amp=0.12)

    # 13.4-17.4 count-up: thicken on C, add a shimmer layer
    add(buf, bass_note(BASS["C"], 4.0, 0.26), 13.4)
    add(buf, pad(CHORDS["C"], 4.0, 0.13, attack=0.4, release=0.8), 13.4)
    add(buf, pad(CHORDS["C_hi"], 4.0, 0.06, attack=0.6, release=0.8), 13.4)

    # 17.4-21.6 main reveal: a bright swell, not a tension riser
    add(buf, swell(CHORDS["Am_hi"], 2.0, 0.15), 17.4)
    add(buf, bass_note(BASS["Am"], 4.2, 0.22), 17.4)
    add(buf, pad(CHORDS["Am"], 4.2, 0.11, attack=0.5, release=1.0), 17.4)
    for k, at in enumerate((18.0, 18.55, 19.1)):
        add(buf, pluck(660 - k * 60, amp=0.16), at)

    # 21.6-27.2 steady confidence through the middle beats
    _walk_progression(buf, ["F", "C", "G", "Am"], 21.6, 27.2, bar, 0.22, 0.10, stab=False)

    # 27.2-38.3 resolve to brightness for the closing evidence beats
    _walk_progression(buf, ["C", "G", "Am", "F"], 27.2, 38.3, bar, 0.26, 0.13, stab=True, stab_amp=0.10)

    # 38.3-44.2 bookend + end card: resolve fully, warm sustained C major
    add(buf, bass_note(BASS["C"], 5.9, 0.24), 38.3)
    add(buf, pad(CHORDS["C"], 5.9, 0.15, attack=1.0, release=3.0), 38.3)
    add(buf, pad(CHORDS["C_hi"], 5.9, 0.07, attack=1.5, release=3.0), 38.3)

    # master: gentle dips only, no near-silence, plain outro fade
    buf = envelope_master(
        buf,
        [(0, 0.85), (4.8, 0.92), (17.3, 0.95), (17.5, 1.0), (26.6, 0.8), (27.2, 0.95), (43.0, 1.0), (44.2, 0.0)],
    )
    write_wav(OUT / "dark_bed.wav", buf)


def cine_bed() -> None:
    """A slower, warmer alternative bed."""
    DUR = 45.5
    beat = 60 / 92
    bar = beat * 4
    buf = np.zeros(int(DUR * SR))

    add(buf, pad(CHORDS["C"], 9.6, 0.13, attack=2.2, release=1.0), 0)
    add(buf, bass_note(BASS["C"], 9.6, 0.18), 0)
    add(buf, crackle(9.4, 0.03), 0)

    _walk_progression(buf, ["C", "G", "Am", "F"], 9.4, 37.6, bar, 0.24, 0.10, stab=True, stab_amp=0.11)

    add(buf, pad(CHORDS["Am"], 12.5, 0.08, attack=2.0, release=1.5), 13.4)
    add(buf, pad(CHORDS["G"], 8.0, 0.09, attack=1.5, release=1.5), 25.4)

    add(buf, bass_note(BASS["C"], 8.0, 0.24), 37.5)
    add(buf, pad(CHORDS["C"], 8.0, 0.14, attack=1.2, release=3.2), 37.5)
    add(buf, pad(CHORDS["C_hi"], 8.0, 0.06, attack=1.5, release=3.2), 37.5)

    buf = envelope_master(
        buf,
        [(0, 0.9), (5.9, 0.9), (6.05, 0.55), (6.55, 0.55), (6.9, 0.95), (44.3, 1.0), (45.5, 0.0)],
    )
    write_wav(OUT / "cine_bed.wav", buf)


if __name__ == "__main__":
    dark_bed()
    cine_bed()
