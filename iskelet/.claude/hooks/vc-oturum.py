#!/usr/bin/env python3
"""Oturum açılış notu: asistana projenin o anki durumunu birkaç satırla verir.

Asistan oturum başında klasörde dolaşıp aramaz. Docker'a ve Git'e en çok birkaç saniye sorulur; cevap gelmezse
not yine yazılır. Yalnız Python'un kendi kütüphanesini kullanır. Elle de çalışır:
python .claude/hooks/vc-oturum.py
"""

from __future__ import annotations

import re
import subprocess
import sys
from datetime import date, datetime
from pathlib import Path

KOK = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(KOK))
sys.dont_write_bytecode = True  # proje kökünde __pycache__ bırakılmaz
import vc  # noqa: E402  (projenin kökündeki vc.py: proje adı ve adres aynı yerden okunur)


def calistir(komut: list[str]) -> str | None:
    try:
        sonuc = subprocess.run(komut, capture_output=True, text=True, timeout=4, cwd=KOK)
    except (OSError, subprocess.TimeoutExpired):
        return None
    return sonuc.stdout if sonuc.returncode == 0 else None


def uygulama() -> str:
    if hasattr(vc, "uygulama_durumu"):  # Docker'sız proje türü: vc.py kendisi söyler
        return vc.uygulama_durumu()
    try:
        ad = vc.proje_adi()
    except Exception:  # noqa: BLE001  (not her koşulda yazılmalı)
        return "proje adı okunamadı"
    cikti = calistir(["docker", "ps", "--filter", f"label=com.docker.compose.project={ad}", "--format", "{{.Names}}"])
    if cikti is None:
        return "Docker çalışmıyor ya da yanıt vermedi"
    parca = len(cikti.split())
    if not parca:
        return "kapalı (açmak için: python vc.py ac)"
    return f"açık, {vc.adres()} ({parca} parça). Ürün sahibinin açtığı uygulamayı kapatma."


def belgeler() -> str:
    durumlar: dict[str, list[str]] = {}
    soru = 0
    for prd in sorted(KOK.glob("specs/*/PRDs/*/PRD.md")):
        metin = prd.read_text(encoding="utf-8", errors="replace")
        durum = re.search(r"^Status:\s*(\S+)", metin, re.M)
        durumlar.setdefault(durum.group(1) if durum else "?", []).append(prd.parent.name)
        soru += len(set(re.findall(r"Open Question (\d+)", metin)))
    if not durumlar:
        return "Gereksinim belgesi yok. Yeni özellik /vc-ozellik ile başlar."
    ozet = ", ".join(f"{len(adlar)} {durum}" for durum, adlar in sorted(durumlar.items()))
    bekleyen = durumlar.get("Draft", [])
    ek = f"; onay bekleyen: {', '.join(bekleyen)}" if bekleyen else ""
    return f"Gereksinim belgeleri: {ozet}{ek}; açık soru: {soru}."


def kararlar() -> str | None:
    dosya = KOK / "docs" / "kararlar.md"
    if not dosya.exists():
        return None
    metin = dosya.read_text(encoding="utf-8")
    bos = re.findall(r"^\|\s*([^|]+?)\s*\|\s*\|", metin, re.M)  # karar hücresi boş satırlar
    bos += ["Geliştirme verisi"] if "Uydurma / maskelenmiş / gerçek" in metin else []
    return f"docs/kararlar.md içinde yazılmamış: {', '.join(bos)}. Uygun anda ürün sahibine sor." if bos else None


def kurulum() -> str | None:
    """Taşınmış (arşiv) kopya uyarısı ya da yarım kalmış kurulumun eksikleri."""
    tasindi = KOK / "TASINDI.txt"
    if tasindi.exists():
        return ("BU KOPYA ARŞİVDİR, burada çalışma. " + " ".join(tasindi.read_text(encoding="utf-8").split()) +
                " Kullanıcıya yeni yerde oturum açmasını söyle.")
    sicil = KOK / "docs" / "sicil.md"
    if not sicil.exists():
        return None
    metin = sicil.read_text(encoding="utf-8")
    bitti = re.search(r"^\|\s*Kurulum\s*\|[^|]*\|\s*([^|]*?)\s*\|", metin, re.M)
    if bitti and bitti.group(1):
        return None
    bos = re.findall(r"^\|\s*([^|]+?)\s*\|\s*\|\s*$", metin, re.M)
    eksik = re.findall(r"^- \[ \] (.+)$", metin, re.M)
    rehber = ".vc-taslak/KURULUM.md" if (KOK / ".vc-taslak" / "KURULUM.md").exists() else "docs/sicil.md"
    parcalar = ([f"sicilde boş: {', '.join(bos)}"] if bos else []) + ([f"liste: {'; '.join(eksik)}"] if eksik else [])
    return (f"KURULUM TAMAMLANMADI ({'; '.join(parcalar) or 'işaretleme sorusu sorulmadı'}). Kullanıcıya kısaca "
            f"nerede kalındığını söyle ve {rehber} adımlarıyla devam et.")


YEDEK_GUN = 7


def yedek() -> str | None:
    """Kurulumdan sonra: proje kuruma gönderilene kadar yalnız bu bilgisayarda durur. Son paket (python vc.py
    paketle) bir haftadan eskiyse ya da hiç alınmadıysa ve proje bir haftadan eskiyse hatırlatır."""
    sicil = KOK / "docs" / "sicil.md"
    if not sicil.exists():
        return None
    metin = sicil.read_text(encoding="utf-8")
    if not re.search(r"^\|\s*Kurulum\s*\|[^|]*\|\s*\d", metin, re.M):  # kurulum bitmeden hatırlatılmaz
        return None
    if re.search(r"^\|\s*Kurumda\s*\|\s*\d", metin, re.M):  # kurumda: proje artık depoda da duruyor
        return None
    try:
        son = datetime.strptime(vc.SON_PAKET.read_text(encoding="utf-8").strip(), "%Y-%m-%d %H:%M").date()
    except (OSError, ValueError):
        kurulus = re.search(r"^\|\s*Oluşturma tarihi\s*\|\s*(\d{2}\.\d{2}\.\d{4})", metin, re.M)
        if not kurulus or (date.today() - datetime.strptime(kurulus.group(1), "%d.%m.%Y").date()).days < YEDEK_GUN:
            return None
        return ("Projenin hiç yedeği alınmadı; proje yalnız bu bilgisayarda. Uygun anda kullanıcıya \"projeyi "
                "paketle\" öner ve zip'i Drive gibi bu bilgisayarın dışında bir yere koymasını söyle.")
    gun = (date.today() - son).days
    if gun < YEDEK_GUN:
        return None
    return (f"Projenin son yedeği (paket) {gun} gün önce alındı; proje yalnız bu bilgisayarda. Uygun anda "
            "kullanıcıya \"projeyi paketle\" öner ve zip'i Drive gibi bu bilgisayarın dışında bir yere koymasını "
            "söyle.")


def git() -> str | None:
    cikti = calistir(["git", "status", "--porcelain"])
    if cikti is None:
        return None
    sayi = len(cikti.splitlines())
    return f"Kayda alınmamış değişiklik: {sayi} dosya." if sayi else "Kayda alınmamış değişiklik yok."


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")  # type: ignore[union-attr]
    satirlar = [kurulum(), f"Uygulama: {uygulama()}", belgeler(), kararlar(), git(), yedek()]
    print("Proje durumu (oturum başında otomatik):")
    print("\n".join(f"- {s}" for s in satirlar if s))
    return 0


if __name__ == "__main__":
    sys.exit(main())
