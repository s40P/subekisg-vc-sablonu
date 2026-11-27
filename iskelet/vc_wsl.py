#!/usr/bin/env python3
"""Windows'ta entegrasyon için WSL hazırlığı ve projenin WSL'e taşınması.

    python vc.py wsl            durum: WSL, Ubuntu, araçlar, Docker ve şablonun kayıt klasörü
    python vc.py wsl hazirla    Ubuntu'ya gereken araçları kurar, şablonun kayıt klasörünü açar
    python vc.py wsl tasi       projeyi Ubuntu'daki ~/projeler/<kısa-ad> klasörüne tek kopya olarak taşır

Neden: kurum şablonunun yönetilen incelemesi Windows'ta çalışmıyor (`governance_client.py` Windows'ta bulunmayan
`os.O_NOFOLLOW` ve `os.geteuid()` kullanıyor). Şablon düzeltilene kadar entegrasyon WSL'deki Ubuntu'da, projenin
tek kopyasında ve Claude masaüstü uygulamasının WSL oturumunda yapılır. Geliştirme Windows'ta sürer.
Yalnız Python'un kendi kütüphanesini kullanır; vc.py üzerinden çağrılır.
"""

from __future__ import annotations

import os
import shutil
import subprocess
import time

from vc import KOK, Hata, compose, yanit, yaz

KAYIT_KOKU = "/var/lib/kt-scaffold/governance"  # şablonun Linux'taki ortak kayıt klasörü; bir kez 1777 kipinde açılır
ROOT_HAZIRLIK = f"""set -e
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq
apt-get install -y -qq git python3 python3-venv python3-pip curl ca-certificates ripgrep >/dev/null
install -d -m 1777 {KAYIT_KOKU}
"""
UBUNTU_KUR = ("Ubuntu kurulu değil. Kurmak için Claude'a \"Ubuntu'yu kur\" deyin ya da: wsl --install -d Ubuntu-24.04 "
              "(yönetici izni ister; bitince bilgisayar yeniden başlayabilir). Sonra Başlat menüsünden Ubuntu'yu açıp "
              "Linux kullanıcı adı ve parolası belirleyin; parolayı Claude'a yazmayın.")


def _wsl() -> str:
    yol = shutil.which("wsl") or shutil.which("wsl.exe")
    if os.name != "nt":
        raise Hata("Bu komut yalnız Windows'ta çalışır. macOS ve Linux'ta entegrasyon projenin kendi klasöründe yapılır.")
    if not yol:
        raise Hata(UBUNTU_KUR)
    return yol


def dagitimlar() -> list[str]:
    sonuc = subprocess.run([_wsl(), "-l", "-q"], capture_output=True)
    metin = sonuc.stdout.decode("utf-16-le", "replace").replace("\x00", "")
    return [s.strip() for s in metin.splitlines() if s.strip() and not s.strip().startswith("docker-desktop")]


def dagitim() -> str:
    """Kullanılacak Ubuntu: VC_WSL_DAGITIM ile seçilebilir; yoksa ilk Ubuntu."""
    var = dagitimlar()
    secilen = os.environ.get("VC_WSL_DAGITIM") or next((d for d in var if d.lower().startswith("ubuntu")), "")
    if secilen not in var:
        raise Hata(UBUNTU_KUR)
    return secilen


def icinde(komut: str, root: bool = False, saniye: int = 900) -> subprocess.CompletedProcess[str]:
    """Ubuntu'da bash komutu çalıştırır. root: WSL'in yönetici hakkıyla (parola sorulmaz)."""
    kim = ["-u", "root"] if root else []
    # -e: komut Ubuntu'nun kabuğundan geçmeden verilir; tırnak, $ ve satır sonu olduğu gibi bash'e ulaşır
    return subprocess.run([_wsl(), "-d", dagitim(), *kim, "-e", "bash", "-lc", komut],
                          capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=saniye)


def _denetimler() -> list[tuple[str, bool, str]]:
    """(ne, tamam mı, eksikse ne yapılır)"""
    d = dagitim()
    python = icinde("python3 -c 'import sys; print(sys.version_info >= (3, 12))'").stdout.strip() == "True"
    git = icinde("command -v git >/dev/null").returncode == 0
    kok = icinde(f"stat -c %a {KAYIT_KOKU} 2>/dev/null").stdout.strip() == "1777"
    docker = icinde("docker info >/dev/null 2>&1").returncode == 0
    hazirla = "python vc.py wsl hazirla"
    return [
        (f"Ubuntu ({d})", True, ""),
        ("Python 3.12 ya da üstü", python, f"{hazirla}; yine eksikse Ubuntu-24.04 kurun"),
        ("Git", git, hazirla),
        (f"Şablonun kayıt klasörü ({KAYIT_KOKU})", kok, hazirla),
        ("Docker", docker, "Docker Desktop'ta Settings > Resources > WSL integration altında "
                           f"{d} dağıtımını açın, Apply & restart deyin"),
    ]


def durum() -> list[str]:
    eksik = []
    for ne, tamam, cozum in _denetimler():
        yaz(f"{'✓' if tamam else '✗'} {ne}")
        if not tamam:
            eksik.append(f"{ne}: {cozum}")
    return eksik


def hazirla() -> None:
    d = dagitim()
    yaz(f"Ubuntu ({d}) hazırlanıyor: Git, Python araçları ve şablonun kayıt klasörü (birkaç dakika sürebilir)...")
    sonuc = icinde(ROOT_HAZIRLIK, root=True)
    if sonuc.returncode != 0:
        yaz((sonuc.stdout + sonuc.stderr).strip()[-1500:])
        raise Hata("Ubuntu hazırlanamadı (yukarıdaki iletiye bakın). İnternet bağlantısını denetleyip yeniden deneyin.")
    eksik = durum()
    if eksik:
        raise Hata("Kalan eksikler:\n" + "\n".join(f"  - {e}" for e in eksik))
    yaz("\nUbuntu entegrasyona hazır. Projeyi taşımak için: python vc.py wsl tasi")


def _git(*arguman: str) -> str:
    sonuc = subprocess.run(["git", *arguman], cwd=KOK, capture_output=True, text=True, encoding="utf-8")
    if sonuc.returncode != 0:
        raise Hata(f"git {' '.join(arguman)}: {sonuc.stderr.strip()}")
    return sonuc.stdout


def tasi() -> None:
    if (KOK / "TASINDI.txt").exists():
        raise Hata("Bu kopya zaten taşınmış: " + (KOK / "TASINDI.txt").read_text(encoding="utf-8").strip())
    eksik = [e for e in durum() if not e.startswith("Docker")]  # Docker taşımadan sonra da açılabilir
    if eksik:
        raise Hata("Önce Ubuntu hazırlanmalı:\n" + "\n".join(f"  - {e}" for e in eksik))
    if _git("status", "--porcelain").strip():
        raise Hata("Kayda alınmamış değişiklik var. Taşıma yalnız kayıttaki hâli götürür; önce kayıt alın.")
    if compose("ps", "-q", yakala=True).stdout.strip():
        raise Hata("Uygulama açık. WSL'deki kopya aynı adı ve veritabanını kullanır; önce kapatın: python vc.py kapat")
    kisa = yanit("product_slug")
    kaynak = subprocess.run([_wsl(), "-d", dagitim(), "-e", "wslpath", "-a", str(KOK)],
                            capture_output=True, text=True).stdout.strip()
    if not kaynak.startswith("/"):
        raise Hata("Proje klasörünün Ubuntu'daki yolu bulunamadı.")
    hedef = f"$HOME/projeler/{kisa}"
    komut = (f'set -e; test ! -e "{hedef}" || {{ echo "{hedef} zaten var" >&2; exit 3; }}; mkdir -p "$HOME/projeler"; '
             f'git clone -q --no-hardlinks "{kaynak}" "{hedef}"; cd "{hedef}"; git remote remove origin; '
             'echo "$HOME/projeler/' + kisa + '"; whoami')
    sonuc = icinde(komut)
    if sonuc.returncode != 0:
        raise Hata("Proje taşınamadı: " + sonuc.stderr.strip()[-600:])
    yeni_yol, kullanici = sonuc.stdout.split()[-2:]
    windows_yolu = rf"\\wsl.localhost\{dagitim()}{yeni_yol.replace('/', chr(92))}"
    (KOK / "TASINDI.txt").write_text(
        f"Bu proje {time.strftime('%d.%m.%Y')} tarihinde entegrasyon için WSL'e taşındı.\n"
        f"Yeni yeri: {yeni_yol} (Ubuntu: {dagitim()}, kullanıcı: {kullanici})\n"
        f"Windows'tan görünen yolu: {windows_yolu}\n"
        "Bu klasör artık arşivdir; burada çalışılmaz.\n", encoding="utf-8")
    yaz(f"✓ Proje taşındı: {yeni_yol}\n  Windows'tan görünen yolu: {windows_yolu}\n")
    yaz("Sıradaki adım: Claude masaüstü uygulamasında yeni bir oturum açın; ortam seçicide WSL'i ve "
        f"{dagitim()} dağıtımını seçin, klasör olarak {yeni_yol} klasörünü verin. Bu Windows kopyası artık arşivdir.")


def main(arguman: list[str]) -> None:
    islem = arguman[0] if arguman else "durum"
    if islem == "durum":
        eksik = durum()
        yaz("\nEksikler:\n" + "\n".join(f"  - {e}" for e in eksik) if eksik else "\nUbuntu entegrasyona hazır.")
    elif islem == "hazirla":
        hazirla()
    elif islem == "tasi":
        tasi()
    else:
        raise Hata("Kullanım: python vc.py wsl [durum|hazirla|tasi]")
