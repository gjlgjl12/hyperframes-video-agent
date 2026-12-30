"""合成《动量守恒》60 秒微课的氛围 BGM（纯 Python）。

用法：python scripts/gen_bgm_momentum.py
输出：assets/audio/mom_bgm.wav
"""
import math
import os
import struct
import wave

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "audio", "mom_bgm.wav")
SR = 22050
DUR = 60.0
N = int(SR * DUR)


def write_wav(path, samples):
    peak = max(1e-9, max(abs(s) for s in samples))
    g = 0.5 / peak
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        data = b"".join(struct.pack("<h", int(max(-1.0, min(1.0, s * g)) * 32767)) for s in samples)
        w.writeframes(data)


def env(t, dur, a=2.2, r=2.2):
    if t < 0 or t > dur:
        return 0.0
    if t < a:
        return t / a
    if t > dur - r:
        return max(0.0, (dur - t) / r)
    return 1.0


def add_pad(buf, start, dur, freqs, amp=0.09):
    i0 = int(start * SR)
    i1 = min(N, int((start + dur) * SR))
    for n in range(i0, i1):
        t = (n - i0) / SR
        e = env(t, dur)
        v = 0.0
        for k, f in enumerate(freqs):
            ph = 2 * math.pi * f * t
            v += math.sin(ph) + 0.45 * math.sin(ph * 1.002 + k)
        buf[n] += e * v * amp / len(freqs)


def add_bell(buf, t0, freq, amp=0.14):
    i0 = int(t0 * SR)
    length = min(int(2.6 * SR), N - i0)
    for n in range(length):
        t = n / SR
        e = math.exp(-t * 2.6)
        if e < 0.0008:
            break
        buf[i0 + n] += (math.sin(2 * math.pi * freq * t) * e +
                        math.sin(2 * math.pi * freq * 2.01 * t) * e * 0.2) * amp * 0.5


def main():
    buf = [0.0] * N
    # 8 段和声，每段 7.5s，交叠 2.2s：Dm - Bb - F - C 循环两次（略带宇宙感的小调色彩）
    chords = [
        (0.0, 9.7, [73.42, 110.00, 174.61, 261.63]),      # Dm7
        (7.5, 9.7, [58.27, 87.31, 146.83, 233.08]),       # Bbmaj7
        (15.0, 9.7, [87.31, 130.81, 220.00, 329.63]),     # Fmaj7
        (22.5, 9.7, [65.41, 98.00, 164.81, 246.94]),      # Cmaj7
        (30.0, 9.7, [73.42, 110.00, 174.61, 261.63]),     # Dm7
        (37.5, 9.7, [58.27, 87.31, 146.83, 220.00]),      # Bb
        (45.0, 9.7, [87.31, 130.81, 220.00, 329.63]),     # Fmaj7
        (52.5, 7.5, [65.41, 98.00, 164.81, 246.94]),      # C
    ]
    for s, d, fr in chords:
        add_pad(buf, s, d, fr, amp=0.11)

    bells = [
        (1.2, 587.33), (4.2, 698.46), (8.4, 466.16), (12.2, 587.33),
        (16.0, 659.25), (19.4, 880.00), (23.6, 493.88), (27.2, 659.25),
        (31.0, 587.33), (34.6, 783.99), (38.4, 587.33), (42.2, 698.46),
        (46.0, 659.25), (49.4, 880.00), (53.2, 587.33), (57.0, 783.99),
    ]
    for t0, f in bells:
        add_bell(buf, t0, f, amp=0.13)

    fi = int(1.0 * SR)
    fo = int(3.0 * SR)
    for n in range(fi):
        buf[n] *= n / fi
    for n in range(fo):
        buf[N - 1 - n] *= n / fo

    write_wav(OUT, buf)
    print("DONE", OUT)


if __name__ == "__main__":
    main()
