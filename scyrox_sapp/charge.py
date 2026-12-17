"""Farenin en son ne zaman, yüzde kaça kadar şarj edildiği.

Fare bunu kendisi tutmaz; uygulama gördüklerinden çıkarır. Sürekli ölçüm yoktur:

  - Fare bu bilgisayara kabloyla bağlandıysa, kablonun çıkarıldığı an Windows
    bildiriminden bilinir; hemen ardından yapılan ölçüm yüzdeyi verir (kesin).
  - Başka yerde (adaptör, başka bilgisayar, uygulama kapalıyken) şarj edildiyse
    sonraki ölçümde pilin yükselmiş olmasından anlaşılır; saat bilinemez,
    tarih yaklaşıktır.

Kayıt model başınadır (cid:mid; dongle seri numarası vermiyor) ve prefs.py ile
saklanır.
"""

from __future__ import annotations

import time
from dataclasses import dataclass
from typing import Optional

from . import prefs
from .device import Battery

MIN_RISE = 10            # %5'lik adımda bir kademe oynama şarj sayılmasın
FRESH_S = 3600           # kablo çıktıktan sonra bu süre içindeki ölçüm "şarj sonu" yüzdesidir


@dataclass(frozen=True)
class Charge:
    time: float
    percent: int
    approx: bool         # tam zamanı bilinmiyor


class ChargeLog:
    """Saklanan durum: last (son kablosuz ölçüm), open (süren ya da sonucu
    beklenen şarj) ve charge (gösterilecek son şarj)."""

    def last(self, key: str) -> Optional[Charge]:
        c = prefs.charge_state(key).get("charge")
        return Charge(c["time"], c["percent"], c["approx"]) if c else None

    def plugged(self, key: str, now: Optional[float] = None) -> None:
        """Fare kabloyla bağlandı (ya da uygulama açıldığında zaten bağlıydı)."""
        now = time.time() if now is None else now
        st = prefs.charge_state(key)
        op = st.setdefault("open", {"start": st.get("last", {}).get("percent")})
        op.pop("ended", None)                # kablo kısa süre çıkıp geri takıldı: aynı şarj
        op["seen"] = now
        prefs.set_charge_state(key, st)

    def unplugged(self, key: str, now: Optional[float] = None) -> None:
        """Kablo çıkarıldı: zaman belli, yüzde sıradaki ölçümle gelecek."""
        st = prefs.charge_state(key)
        if "open" in st:
            st["open"]["ended"] = time.time() if now is None else now
            prefs.set_charge_state(key, st)

    def measured(self, key: str, b: Battery, wired: bool, now: Optional[float] = None) -> None:
        now = time.time() if now is None else now
        st = prefs.charge_state(key)
        if wired or b.charging:
            op = st.setdefault("open", {"start": st.get("last", {}).get("percent")})
            op.pop("ended", None)
            op["seen"] = now
            # Başlangıç: bilinen en düşük değer (kablo takılınca okunan yüzde yükselebiliyor)
            op["start"] = b.percent if op["start"] is None else min(op["start"], b.percent)
            prefs.set_charge_state(key, st)
            return

        op, last = st.pop("open", None), st.get("last")
        if op is not None:
            if op["start"] is None or b.percent > op["start"]:
                ended = op.get("ended")
                st["charge"] = {"time": ended or op["seen"], "percent": b.percent,
                                "approx": ended is None or now - ended > FRESH_S}
        elif last is not None and b.percent >= last["percent"] + MIN_RISE:
            st["charge"] = {"time": now, "percent": b.percent, "approx": True}
        st["last"] = {"percent": b.percent, "time": now}
        prefs.set_charge_state(key, st)
