"""Uji tanda jeda antarkanal dan anggaran waktu. Python 3.10+, NumPy.
Data sintetis deterministik. Tidak memuat rekaman, model motor atau alarm nyata.
"""
from pathlib import Path
import csv
import itertools
import numpy as np

FS = 48_000
C = 343.0
N = 12_000  # 250 ms
# x ke kanan, y ke depan. Koordinat perkiraan dalam meter, relatif ke bumper.
MIC = np.array([(x, y) for x in (-0.9, 0.9) for y in (3.6, 1.8, 0.0)])
SIDES = ("kiri", "kanan")
GRID = np.array([(x, y) for x in (-3, -2, -1.5, 1.5, 2, 3)
                 for y in np.arange(-16, -0.2, 0.25)])
DIST = np.linalg.norm(GRID[:, None] - MIC, axis=2)


def synthetic(source, rng):
    # Derau pita lebar acak, bukan tiruan karakteristik mesin.
    f = np.fft.rfftfreq(N, 1 / FS)
    sig = np.fft.rfft(rng.normal(size=N))
    sig[(f < 120) | (f > 4000)] = 0
    d = np.linalg.norm(MIC - source, axis=1)
    phase = np.exp(-2j * np.pi * f[None, :] * d[:, None] / C)
    return np.fft.irfft(sig * phase, n=N) / d[:, None]


def estimate(samples, channels):
    """SRP-PHAT sederhana pada grid dua sisi. Hanya memeriksa arah sumber bunyi."""
    spec = np.fft.rfft(samples * np.hanning(N), n=N * 2)
    freq = np.fft.rfftfreq(N * 2, 1 / FS)
    band = (freq >= 120) & (freq <= 4000)
    scores = np.zeros(len(GRID))
    for i, j in itertools.combinations(channels, 2):
        cross = spec[i] * np.conj(spec[j])
        gcc = np.fft.irfft(band * cross / np.maximum(abs(cross), 1e-10), n=N * 2)
        lag = np.rint((DIST[:, i] - DIST[:, j]) * FS / C).astype(int)
        scores += gcc[lag % len(gcc)]
    peak_l = scores[GRID[:, 0] < 0].max()
    peak_r = scores[GRID[:, 0] > 0].max()
    if np.isclose(peak_l, peak_r):
        return "ragu"
    return SIDES[int(peak_r > peak_l)]


def timing(velocity_kmh, audio_latency_ms, camera_latency_ms=100):
    v = velocity_kmh / 3.6
    return (10 - 7) / v - (audio_latency_ms - camera_latency_ms) / 1000


def run():
    rng = np.random.default_rng(20261228)
    rows = []
    assert estimate(np.zeros((6, N)), range(6)) == "ragu"
    for trial in range(1,11):
        for side, sign in zip(SIDES, (-1, 1)):
            for distance in (3, 7, 12):
                source = np.array([sign * 2.2, -distance])
                reference = synthetic(source, rng)
                noise = rng.normal(0, 0.002, reference.shape)
                rival = synthetic(np.array([-sign * 2.2, -14]), rng)
                for other in (0, 1, 2, 4, 8):
                    label = "tunggal" if other == 0 else "pengganggu"
                    sample = reference + noise + other * rival
                    two = estimate(sample, [2, 5])
                    six = estimate(sample, range(6))
                    if label == "tunggal":
                        assert two == six == side, (side, distance, two, six)
                    delay = (np.linalg.norm(source-MIC[2]) - np.linalg.norm(source-MIC[5])) / C
                    rows.append([trial, label, side, distance, other, round(delay * 1000, 3), two, six])
    out = Path(__file__).with_name("hasil_sintetis.csv")
    with out.open("w", encoding="utf-8-sig", newline="") as handle:
        w = csv.writer(handle)
        w.writerow(["ulangan", "kondisi", "sisi_target", "jarak_longitudinal_m", "pengali_amplitudo_pengganggu",
                    "jeda_teoretis_L3_minus_R3_ms", "dua_kanal", "enam_kanal"])
        w.writerows(rows)
    for latency, expected in [(200, 0.44), (350, 0.29), (640, 0)]:
        diff = timing(20, latency)
        assert np.isclose(diff, expected)
        print(f"Latensi audio {latency} ms menghasilkan selisih {diff:.2f} s")
    for amp in (0,1,2,4,8):
        group = [r for r in rows if r[4] == amp]
        print(amp, "x pengganggu. Dua kanal / enam kanal, dari", len(group),
              [sum(r[2] == r[i] for r in group) for i in (-2,-1)])


if __name__ == "__main__":
    run()
