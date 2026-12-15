#!/usr/bin/env python3
"""Taslağı yayına hazırlar.

    python araclar/yayin.py denetle   GitHub'a göndermeden önce: sürüm, artık dosya, yer tutucu, satır sınırı
    python araclar/yayin.py zip       Drive için zip: Git'e kaydedilmiş hâlden, taslağın yanına yazılır

Yalnız Python'un kendi kütüphanesini ve Git'i kullanır.
"""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

TASLAK = Path(__file__).resolve().parent.parent
KOK_ICERIK = {".claude", ".git", ".github", ".gitattributes", ".gitignore", ".taslak-gelistirme", "_notlar", "ACIK-KARARLAR.md", "CLAUDE.md",
              "KURULUM.md", "README.md", "SURUM", "araclar", "iskelet", "kategoriler", "paylasim", "standart",
              "temalar", "turler"}
ARTIK = {"node_modules", "dist", "__pycache__", ".venv", ".data", ".pytest_cache", ".mypy_cache", ".ruff_cache",
         "test-results", "playwright-report", "coverage"}
# Kurulumda projeye kopyalanan ya da projeyi kuran kısımlar
PROJEYE_GIDEN = ("iskelet/", "standart/", "kategoriler/", "temalar/", "turler/", "araclar/yeni_proje.py")
BASLATICI_ON_EKI =("Projeyi-Ac.", "Projeyi-Kapat.", "Yonetici-Olustur.")


def git(*arguman: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(["git", *arguman], cwd=TASLAK, capture_output=True, text=True, encoding="utf-8")


def surum() -> str:
    return (TASLAK / "SURUM").read_text(encoding="utf-8").strip()


def _surum_sirasi(metin: str) -> tuple[int, ...]:
    return tuple(int(p) for p in metin.strip().split("."))


def denetle() -> int:
    hatalar: list[str] = []
    uyarilar: list[str] = []
    fazla = sorted(a.name for a in TASLAK.iterdir() if a.name not in KOK_ICERIK)
    if fazla:
        hatalar.append(f"Taslağın kökünde beklenmeyen dosya ya da klasör: {', '.join(fazla)}")
    for klasor, alt, dosyalar in os.walk(TASLAK):
        alt[:] = [a for a in alt if a not in (".git", "_notlar")]
        for ad in [a for a in alt if a in ARTIK]:
            hatalar.append(f"Deneme artığı: {Path(klasor, ad).relative_to(TASLAK).as_posix()}")
        alt[:] = [a for a in alt if a not in ARTIK]
        for ad in dosyalar:
            yol = Path(klasor, ad).relative_to(TASLAK).as_posix()
            if ad == ".env" or (yol.startswith("iskelet/") and "/" not in yol[8:] and ad.startswith(BASLATICI_ON_EKI)):
                hatalar.append(f"Depoya girmemesi gereken dosya: {yol}")
    if "{{TASLAK_DEPOSU}}" in (TASLAK / "paylasim" / "CLAUDE.md").read_text(encoding="utf-8"):
        hatalar.append("paylasim/CLAUDE.md içinde deponun adresi yazılmamış ({{TASLAK_DEPOSU}}).")
    for yonerge in ("iskelet/CLAUDE.md", "turler/yerel/CLAUDE.md", "turler/statik/CLAUDE.md"):
        satir = len((TASLAK / yonerge).read_text(encoding="utf-8").splitlines())
        if satir > 60:
            hatalar.append(f"{yonerge} {satir} satır; en çok 60 olmalı.")
    if git("rev-parse", "--git-dir").returncode != 0:
        uyarilar.append("Taslak bir Git deposu değil; sürüm karşılaştırması yapılmadı.")
    else:
        if git("status", "--porcelain").stdout.strip():
            uyarilar.append("Kayda alınmamış değişiklik var; gönderilen yalnız kayıttaki hâldir.")
        uzak = git("show", "origin/main:SURUM")
        if uzak.returncode == 0:
            # Kurulan projelere giden kısımlar değiştiyse sürüm artmalı; yalnız belge ya da kurulum adımı
            # değiştiyse artış gerekmez
            degisen = [d for d in git("diff", "--name-only", "origin/main", "HEAD").stdout.split()
                       if d.startswith(PROJEYE_GIDEN)]
            if degisen and _surum_sirasi(surum()) <= _surum_sirasi(uzak.stdout):
                hatalar.append(f"GitHub'daki sürümden sonra projelere giden {len(degisen)} dosya değişti ama SURUM "
                               f"artırılmadı ({surum()}).")
    for u in uyarilar:
        print(f"! {u}")
    for h in hatalar:
        print(f"✗ {h}")
    if hatalar:
        return 1
    print(f"✓ Taslak {surum()} yayına hazır.")
    return 0


def zip_yap() -> int:
    if git("rev-parse", "HEAD").returncode != 0:
        print("✗ Zip, Git'e kaydedilmiş hâlden yapılır; taslak henüz bir Git deposu değil ya da kayıt yok.")
        return 1
    hedef = TASLAK.parent / f"vc-proje-taslagi-{surum()}.zip"
    sonuc = git("archive", "--format=zip", "--prefix=vc-proje-taslagi/", "-o", str(hedef), "HEAD")
    if sonuc.returncode != 0:
        print(f"✗ {sonuc.stderr.strip()}")
        return 1
    print(f"✓ {hedef} ({hedef.stat().st_size / 1e6:.1f} MB). Drive'daki eski zip'in yerine koyun.")
    return 0


def main() -> int:
    for akis in (sys.stdout, sys.stderr):
        akis.reconfigure(encoding="utf-8")  # type: ignore[union-attr]
    islem = sys.argv[1] if len(sys.argv) > 1 else ""
    if islem == "denetle":
        return denetle()
    if islem == "zip":
        return zip_yap()
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main())
