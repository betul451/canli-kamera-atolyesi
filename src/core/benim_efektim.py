# ADIM 5 — kendi efektin. Tek kural: kare alır, AYNI BOYUTTA kare döndürür (uint8).
# t = program başlayalı geçen saniye; zamanla değişen efektler için.
from __future__ import annotations

import numpy as np


def popart(kare: np.ndarray, t: float) -> np.ndarray:
    """Örnek: kareyi küçült, dört köşeye farklı renk sırasıyla koy."""
    k = kare[::2, ::2]
    ust = np.hstack([k, 255 - k])
    alt = np.hstack([k[:, :, [1, 2, 0]], k[:, :, [2, 0, 1]]])
    return np.vstack([ust, alt])


def hayalet(kare: np.ndarray, t: float) -> np.ndarray:
    """Kırmızı kanalı sola, mavi kanalı sağa kaydırarak RGB glitch/hayalet efekti."""
    sonuc = kare.copy()
    kayma = 10
    sonuc[:, :, 0] = np.roll(kare[:, :, 0], -kayma, axis=1)  # Kırmızı sola
    sonuc[:, :, 2] = np.roll(kare[:, :, 2], kayma, axis=1)   # Mavi sağa
    return sonuc.astype(np.uint8)


def dalga(kare: np.ndarray, t: float) -> np.ndarray:
    """Her satırı sinüs dalgası kadar kaydırır (t ile zamanla hareket eder)."""
    sonuc = kare.copy()
    yukseklik = kare.shape[0]
    for y in range(yukseklik):
        kayma = int(10 * np.sin(y / 25.0 + 4.0 * t))
        sonuc[y] = np.roll(kare[y], kayma, axis=0)
    return sonuc.astype(np.uint8)


# Yeni efektini yazınca buraya ekle: "isim": fonksiyon
EFEKTLER = {
    "Pop-art": popart,
    "Hayalet": hayalet,
    "Dalga": dalga,
}