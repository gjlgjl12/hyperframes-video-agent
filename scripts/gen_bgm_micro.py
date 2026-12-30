"""合成《TTS 和双工语音的区别》微课的 18 秒氛围 BGM（纯 Python）。

用法：python scripts/gen_bgm_micro.py
输出：assets/audio/bgm.wav
"""
import math
import os
import struct
import wave

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "audio", "bgm.wav")
SR = 22050
DUR = 18.0
N = int(SR * DUR)


def write_wav(path, samples):
    peak = max(1e-9, max(abs(s) for s in samples))
    g = 0.55 / peak
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        data = b"".join(struct.pack("<h", int(max(-1.0, min(1.0, s * g)) * 32767)) for s in samples)
        w.writeframes(data)


def env_adsr(t, dur, a=1.5, r=1.5):
    if t < 0 or t > dur:
        return 0.0
    if t < a:
        return t / a
    if t > dur - r:
        return max(0.0, (dur - t) / r)
    return 1.0


def add_pad(buf, start, dur, freqs, amp=0.10):
    i0 = int(start * SR)
    i1 = min(N, int((start + dur) * SR))
    for n in range(i0, i1):
        t = (n - i0) / SR
        e = env_adsr(t, dur)
        v = 0.0
        for k, f in enumerate(freqs):
            ph = 2 * math.pi * f * t
            v += math.sin(ph) + 0.5 * math.sin(ph * 1.002 + k)
        buf[n] += e * v * amp / len(freqs)


def add_bell(buf, t0, freq, amp=0.18, decay=0.9):
    i0 = int(t0 * SR)
    length = min(int(2.4 * SR), N - i0)
    for n in range(length):
        t = n / SR
        e = math.exp(-t * decay * 3.0)
        if e < 0.0008:
            break
        buf[i0 + n] += (math.sin(2 * math.pi * freq * t) * e +
                        math.sin(2 * math.pi * freq * 2.01 * t) * e * 0.2) * amp * 0.5


def main():
    buf = [0.0] * N
    # 四段暖色和声：Fmaj7 → Dm7 → Bb → C，各 4.5s，交叠 1.5s
    chords = [
        (0.0, 5.4, [87.31, 130.81, 220.00, 329.63]),    # Fmaj7
        (4.5, 5.4, [73.42, 110.00, 174.61, 261.63]),    # Dm7
        (9.0, 5.4, [58.27, 87.31, 146.83, 220.00]),     # Bb
        (13.5, 4.6, [65.41, 98.00, 164.81, 196.00]),    # C
    ]
    for s, d, fr in chords:
        add_pad(buf, s, d, fr, amp=0.12)

    # 钟琴点缀（很轻，留白）
    bells = [
        (1.0, 659.25), (3.2, 783.99), (5.9, 587.33), (8.0, 880.00),
        (10.4, 698.46), (12.5, 783.99), (14.4, 659.25), (16.4, 880.00),
    ]
    for t0, f in bells:
        add_bell(buf, t0, f, amp=0.16)

    fi = int(0.9 * SR)
    fo = int(1.6 * SR)
    for n in range(fi):
        buf[n] *= n / fi
    for n in range(fo):
        buf[N - 1 - n] *= n / fo

    write_wav(OUT, buf)
    print("DONE", OUT)


if __name__ == "__main__":
    main()
