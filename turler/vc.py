#!/usr/bin/env python3
"""Proje komutları (Docker'sız proje): Windows, macOS ve Linux'ta aynı çalışan tek giriş noktası.

    python vc.py hazirlik         bilgisayar projeyi açmaya hazır mı: eksik programı söyler; çift tıklanan dosyaları yazar
    python vc.py ac [--tarayici]  projeyi bu bilgisayarda açar (arka planda çalışır; pencere kapansa da açık kalır)
    python vc.py kapat            projeyi durdurur
    python vc.py durum            proje açık mı, hangi adreste
    python vc.py denetle          hızlı denetim: ekip kuralları{yerel_hizli}
    python vc.py denetle tam      teslim öncesi tam denetim{yerel_tam}
    python vc.py tema [onizle | sec <ana> [yan,yan]]   renk temalarını gösterir; ana ve yan temaları seçer
    python vc.py paketle          projeyi paylaşmak için zip yapar (büyük klasörler dışarıda)

Bu proje yayınlanmaz ve Docker kullanmaz. Tür: {tur}. Terminal kullanmayanlar için proje klasöründe çift tıklanan
dosyalar vardır: Projeyi-Ac, Projeyi-Kapat (Windows'ta .bat, macOS'ta .command, Linux'ta .sh). Git'e girmezler;
her bilgisayarda "python vc.py hazirlik" o bilgisayarın sistemine göre yazar.
Windows'ta "python" yerine "py" yazılabilir. Yalnız Python'un kendi kütüphanesini kullanır; kurulum gerekmez.
"""

from __future__ import annotations

import os
import platform
import re
import shutil
import signal
import socket
import subprocess
import sys
import time
import traceback
import urllib.error
import urllib.request
import webbrowser
import zipfile
from pathlib import Path

KOK = Path(__file__).resolve().parent
PROJE = "vc-ornek"  # kurulumda projenin kısa adıyla değişir
ON_YUZ = KOK / "app" / "frontend"
# statik: yalnız HTML, CSS ve JavaScript; yerel: derlenen ön yüz (React), Node.js ile çalışır
TUR = "yerel" if (ON_YUZ / "package.json").exists() else "statik"
DURUM = KOK / ".vc"  # Git'in izlemediği yerel durum: açık sunucunun numarası, portu, kaydı
SUNUCU = DURUM / "sunucu"
SON_PAKET = DURUM / "son-paket"  # son paketin zamanı; oturum notu yedek eskiyince hatırlatır
# Komut taslağın içinde çalışıyorsa (proje kurulmadan önceki hazırlık) port ve başlatıcı adımları atlanır
TASLAKTA = (KOK.parent / "SURUM").is_file() and (KOK.parent / "standart").is_dir()
NODE_EN_AZ = (22, 13)


class Hata(Exception):
    """Kullanıcıya iz dökümü olmadan gösterilecek hata."""


def yaz(metin: str = "") -> None:
    print(metin, flush=True)


def sistem() -> str:
    """Bu bilgisayarın sistemi: windows, mac ya da linux."""
    if os.name == "nt":
        return "windows"
    return "mac" if sys.platform == "darwin" else "linux"


def proje_adi() -> str:
    return PROJE


# ---------- Açık sunucu ----------

def _sunucu() -> tuple[int, int] | None:
    """Açık sunucunun süreç numarası ve portu; kapalıysa None."""
    try:
        pid, port = (int(x) for x in SUNUCU.read_text(encoding="utf-8").split())
    except (OSError, ValueError):
        return None
    return (pid, port) if _yanit_veriyor(port) else None


def _yanit_veriyor(port: int) -> bool:
    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{port}/", timeout=2) as yanit:
            return yanit.status == 200
    except (urllib.error.URLError, OSError):
        return False


def adres() -> str:
    acik = _sunucu()
    return f"http://localhost:{acik[1] if acik else 8080}"


def uygulama_durumu() -> str:
    """Oturum notu için tek satır (.claude/hooks/vc-oturum.py)."""
    acik = _sunucu()
    if not acik:
        return "kapalı (açmak için: python vc.py ac)"
    return f"açık, http://localhost:{acik[1]}. Ürün sahibinin açtığı uygulamayı kapatma."


def _port_dolu(port: int) -> bool:
    with socket.socket() as baglanti:
        baglanti.settimeout(0.5)
        if baglanti.connect_ex(("127.0.0.1", port)) == 0:
            return True
    with socket.socket() as dinleyici:
        if os.name != "nt":  # yeni kapanan sunucunun portu bir süre "beklemede" görünür; o port boş sayılır
            dinleyici.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        try:
            dinleyici.bind(("127.0.0.1", port))
        except OSError:
            return True
    return False


def _bos_port() -> int:
    istenen = int(os.environ.get("APP_HTTP_PORT") or "8080")
    port = next((p for p in range(istenen, istenen + 50) if not _port_dolu(p)), None)
    if port is None:
        raise Hata(f"{istenen} ve sonraki 49 port dolu. Açık uygulamaları kapatıp yeniden deneyin.")
    return port


def _arka_planda(komut: list[str], cwd: Path) -> int:
    """Komutu bu pencereden bağımsız başlatır: pencere ya da asistanın komutu kapansa da proje açık kalır."""
    DURUM.mkdir(exist_ok=True)
    kayit = open(DURUM / "sunucu.log", "wb")  # noqa: SIM115  (süreç kapanınca dosya da kapanır)
    secenek: dict[str, object] = {"cwd": str(cwd), "stdout": kayit, "stderr": subprocess.STDOUT, "stdin": subprocess.DEVNULL}
    if os.name == "nt":
        secenek["creationflags"] = 0x00000008 | 0x00000200  # DETACHED_PROCESS | CREATE_NEW_PROCESS_GROUP
    else:
        secenek["start_new_session"] = True
    return subprocess.Popen(komut, **secenek).pid  # type: ignore[arg-type]


def _durdur(pid: int) -> None:
    if os.name == "nt":  # npm kendi altında başka süreç açar; ağacın tamamı kapatılır
        subprocess.run(["taskkill", "/PID", str(pid), "/T", "/F"], capture_output=True)
        return
    try:
        os.killpg(pid, signal.SIGTERM)
    except (ProcessLookupError, PermissionError):
        pass


# ---------- Programlar ----------

KURULUM = {
    "git": {
        "windows": "winget install --id Git.Git -e",
        "mac": "xcode-select --install",
        "linux": "sudo apt install git (Fedora: sudo dnf install git)",
    },
    "node": {
        "windows": "winget install --id OpenJS.NodeJS.LTS -e",
        "mac": "https://nodejs.org adresinden LTS sürümünün macOS kurulumunu indirip açın",
        "linux": "https://nodejs.org/en/download adresindeki LTS kurulumu (paket yöneticisindeki sürüm eski olabilir)",
    },
}


def _npm() -> str:
    yol = shutil.which("npm")
    if not yol:
        raise Hata("Ekranı çalıştıran program (Node.js) kurulu değil. Claude'a \"eksik programları kur\" deyin.")
    return yol


def _node_surumu() -> tuple[int, int] | None:
    if not shutil.which("node"):
        return None
    cikti = subprocess.run(["node", "--version"], capture_output=True, text=True).stdout
    m = re.match(r"v(\d+)\.(\d+)", cikti.strip())
    return (int(m.group(1)), int(m.group(2))) if m else None


def hazirlik(*arguman: str) -> None:
    """Eksik programları sade dille ve kurulum yoluyla söyler. Taslağın içinden: --tur yerel|statik."""
    tur = arguman[arguman.index("--tur") + 1] if "--tur" in arguman[:-1] else TUR
    eksik: list[str] = []
    yaz(f"✓ Python {platform.python_version()}")
    if shutil.which("git"):
        yaz("✓ Git")
    else:
        eksik.append(f"Git kurulu değil. Kurmak için: {KURULUM['git'][sistem()]}")
    if tur == "yerel":
        surum = _node_surumu()
        if surum is None:
            eksik.append(f"Ekranı çalıştıran program (Node.js) kurulu değil. Kurmak için: {KURULUM['node'][sistem()]}")
        elif surum < NODE_EN_AZ:
            eksik.append(f"Node.js {surum[0]}.{surum[1]} eski; {NODE_EN_AZ[0]}.{NODE_EN_AZ[1]} ya da üstü gerekir. "
                         f"Güncellemek için: {KURULUM['node'][sistem()]}")
        else:
            yaz(f"✓ Node.js {surum[0]}.{surum[1]}")
    bos = shutil.disk_usage(KOK).free / 1e9
    yaz(f"✓ Diskte {bos:.0f} GB boş yer" if bos >= 2 else f"! Diskte {bos:.1f} GB boş yer var; en az 2 GB önerilir.")
    if not TASLAKTA:
        baslaticilar()
    if eksik:
        yaz("\nEksikler:\n" + "\n".join(f"  - {e}" for e in eksik))
        raise Hata("Eksikler giderilince yeniden deneyin. Claude'a \"eksik programları kur\" diyebilirsiniz: kurulumu "
                   "sizin onayınızla başlatır, bilgisayarın izin penceresini siz onaylarsınız.")
    yaz("\nBilgisayar hazır.")


def _paketler_guncel() -> bool:
    kilit, kurulu = ON_YUZ / "package-lock.json", ON_YUZ / "node_modules" / ".package-lock.json"
    return kurulu.exists() and kurulu.stat().st_mtime >= kilit.stat().st_mtime


def _paketleri_kur() -> None:
    if _paketler_guncel():
        return
    yaz("  Ekranın paketleri indiriliyor (ilk açılışta bir iki dakika sürer)...")
    sonuc = subprocess.run([_npm(), "ci", "--no-audit", "--no-fund"], cwd=ON_YUZ, capture_output=True, text=True,
                           encoding="utf-8", errors="replace")
    if sonuc.returncode != 0:
        yaz("\n".join((sonuc.stdout + sonuc.stderr).strip().splitlines()[-30:]))
        if re.search(r"CERTIFICATE|SELF_SIGNED|UNABLE_TO_GET_ISSUER", sonuc.stdout + sonuc.stderr):
            raise Hata("Bağlı olunan ağ paketlerin indirilmesini engelliyor (güvenli bağlantıları denetleyen bir kurum "
                       "ağı olabilir). Bilgisayarı ev ya da mobil ağa bağlayıp yeniden deneyin.")
        raise Hata("Ekranın paketleri kurulamadı (yukarıdaki iletiye bakın).")
    yaz("✓ Ekranın paketleri hazır")


def ac(secenek: str = "") -> None:
    if secenek not in ("", "--tarayici"):
        raise Hata("Kullanım: python vc.py ac [--tarayici]")
    acik = _sunucu()
    if acik:
        yaz(f"Proje zaten açık: http://localhost:{acik[1]}")
    else:
        port = _bos_port()
        if TUR == "yerel":
            _paketleri_kur()
            # vite doğrudan çalıştırılır: npm araya girmez, sunucu yalnız bu bilgisayardan açılır
            komut = [shutil.which("node") or "node", "node_modules/vite/bin/vite.js", "--host", "127.0.0.1",
                     "--port", str(port), "--strictPort"]
            cwd = ON_YUZ
        else:
            komut = [sys.executable, "-m", "http.server", str(port), "--bind", "127.0.0.1"]
            cwd = KOK
        pid = _arka_planda(komut, cwd)
        DURUM.mkdir(exist_ok=True)
        SUNUCU.write_text(f"{pid} {port}\n", encoding="utf-8")
        bitis = time.monotonic() + 90
        while not _yanit_veriyor(port):
            if time.monotonic() > bitis:
                kayit = (DURUM / "sunucu.log").read_text(encoding="utf-8", errors="replace")[-2000:]
                raise Hata(f"Proje 90 saniyede açılmadı. Son kayıt:\n{kayit}")
            time.sleep(1)
        yaz(f"✓ Proje açıldı" + (f" (port 8080 doluydu; {port} kullanılıyor)" if port != 8080 else ""))
    yaz(f"\nHazır: {adres()}" + ("  (örnek ekranlar: /tasarim)" if TUR == "yerel" else ""))
    if secenek == "--tarayici":
        webbrowser.open(adres())


def kapat() -> None:
    acik = _sunucu()
    if not acik:
        yaz("Proje zaten kapalı.")
    else:
        _durdur(acik[0])
        yaz("✓ Proje durduruldu")
    SUNUCU.unlink(missing_ok=True)


def durum() -> None:
    yaz(f"Proje türü: {TUR}. Uygulama: {uygulama_durumu()}")


# ---------- Denetim ----------

def adim(ad: str, sonuc: subprocess.CompletedProcess[str]) -> None:
    if sonuc.returncode != 0:
        cikti = re.sub(r"\x1b\[[0-9;]*[A-Za-z]", "", (sonuc.stdout or "") + (sonuc.stderr or "")).strip()
        yaz("\n".join(cikti.splitlines()[-80:]))
        raise Hata(f"✗ {ad}")
    gecen = re.findall(r"Tests\s+(\d+) passed", sonuc.stdout or "")
    yaz(f"✓ {ad}" + (f" ({gecen[-1]} test geçti)" if gecen else ""))


def _calistir(komut: list[str], cwd: Path = KOK) -> subprocess.CompletedProcess[str]:
    ortam = {**os.environ, "NO_COLOR": "1", "FORCE_COLOR": "0"}
    return subprocess.run(komut, cwd=cwd, env=ortam, capture_output=True, text=True, encoding="utf-8", errors="replace")


def _kirik_baglantilar() -> subprocess.CompletedProcess[str]:
    """Statik sayfalardaki yerel bağlantıların (href, src) gösterdiği dosya var mı."""
    kirik = []
    for sayfa in sorted(KOK.rglob("*.html")):
        if {".vc", ".git", "docs", ".claude"} & set(sayfa.relative_to(KOK).parts):
            continue
        for hedef in re.findall(r"""(?:href|src)=["']([^"'#?]+)""", sayfa.read_text(encoding="utf-8", errors="replace")):
            if re.match(r"[a-z]+:|//", hedef):
                continue
            yol = (KOK / hedef.lstrip("/")) if hedef.startswith("/") else (sayfa.parent / hedef)
            if not yol.exists():
                kirik.append(f"{sayfa.relative_to(KOK).as_posix()}: {hedef}")
    return subprocess.CompletedProcess([], 1 if kirik else 0, "\n".join(f"  bulunamadı: {k}" for k in kirik), "")


def denetle(kapsam: str = "hizli") -> None:
    if kapsam not in ("hizli", "tam"):
        raise Hata("Kullanım: python vc.py denetle [hizli|tam]")
    kurallar = KOK / ".claude" / "hooks" / "vc-duzenleme.py"  # asistanın düzenleme kancasıyla aynı tarama
    if kurallar.exists():
        adim("Ekip kuralları (renk, ölçü, fonksiyon boyu)", _calistir([sys.executable, str(kurallar), "--tum"]))
    if TUR == "statik":
        adim("Sayfalardaki bağlantılar", _kirik_baglantilar())
    else:
        _paketleri_kur()
        npm = _npm()
        adim("Ön yüz: kod kuralları", _calistir([npm, "run", "-s", "lint"], ON_YUZ))
        adim("Ön yüz: tipler", _calistir([npm, "run", "-s", "typecheck"], ON_YUZ))
        if kapsam == "tam":
            adim("Ön yüz testleri", _calistir([npm, "test", "--silent"], ON_YUZ))
            adim("Ön yüz derlemesi", _calistir([npm, "run", "-s", "build"], ON_YUZ))
    yaz("\nTam denetim geçti." if kapsam == "tam" else "\nHızlı denetim geçti. Teslimden önce: python vc.py denetle tam")


# ---------- Çift tıklanan dosyalar ----------
# Bu bölüm iskelet/vc.py içindekiyle aynıdır; biri değişirse öteki de değişir.

BASLATICILAR = {  # ad: (açıklama, sırayla çalışan vc.py komutları; biri hata verirse sonrakiler çalışmaz)
    "Projeyi-Ac": ("Projeyi açar: önce bilgisayarı denetler, sonra projeyi başlatıp tarayıcıda açar.",
                   [["hazirlik"], ["ac", "--tarayici"]]),
    "Projeyi-Kapat": ("Projeyi durdurur.", [["kapat"]]),
}
UZANTI = {"windows": ".bat", "mac": ".command", "linux": ".sh"}
SURUM_DENETIMI = "import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)"
PYTHON_YOK = {
    "windows": ["Kurmak için Claude'a \"Python'u kur\" deyin ya da şu komutu çalıştırın: "
                "winget install --id Python.Python.3.12 -e",
                "ya da https://www.python.org/downloads/ adresinden indirin; kurulumda \"Add python.exe to PATH\" "
                "kutusunu işaretleyin."],
    "mac": ["Kurmak için Claude'a \"Python'u kur\" deyin ya da https://www.python.org/downloads/ adresinden macOS "
            "kurulumunu indirin."],
    "linux": ["Kurmak için Claude'a \"Python'u kur\" deyin ya da: sudo apt install python3 "
              "(Fedora: sudo dnf install python3)."],
}


def _kabuk_tirnak(metin: str) -> str:
    """Kabukta çift tırnak içinde aynen yazılacak metin."""
    for ozel in ("\\", '"', "$", "`"):
        metin = metin.replace(ozel, "\\" + ozel)
    return f'"{metin}"'


def _baslatici_metni(hedef_sistem: str, aciklama: str, komutlar: list[list[str]]) -> str:
    if hedef_sistem == "windows":
        satirlar = ["@echo off", "chcp 65001 >nul", 'cd /d "%~dp0"', 'set "PY="',
                    f'py -3 -c "{SURUM_DENETIMI}" >nul 2>&1 && set "PY=py -3"',
                    f'if not defined PY python -c "{SURUM_DENETIMI}" >nul 2>&1 && set "PY=python"',
                    "if not defined PY goto :python_yok", f"rem {aciklama}", 'set "VC_PENCERE=1"',
                    *[f"%PY% vc.py {' '.join(k)} || goto :bitir" for k in komutlar], "goto :bitir", ":python_yok",
                    "echo Python 3.10 ya da üstü bulunamadı.", *[f"echo {s}" for s in PYTHON_YOK["windows"]],
                    ":bitir", "echo.", "pause"]
        return "\r\n".join(satirlar) + "\r\n"  # Windows komut istemi CRLF ister
    bekle_ = "read -r -p \"Kapatmak için Enter'a basın. \" _"
    satirlar = ["#!/bin/bash", 'cd "$(dirname "$0")" || exit 1', 'PY=""', "for aday in python3 python; do",
                f"  if command -v \"$aday\" >/dev/null 2>&1 && \"$aday\" -c '{SURUM_DENETIMI}' >/dev/null 2>&1; then",
                '    PY="$aday"; break', "  fi", "done", 'if [ -z "$PY" ]; then',
                '  echo "Python 3.10 ya da üstü bulunamadı."',
                *[f"  echo {_kabuk_tirnak(s)}" for s in PYTHON_YOK[hedef_sistem]], f"  {bekle_}", "  exit 1", "fi",
                f"# {aciklama}", "export VC_PENCERE=1",
                " && ".join(f'"$PY" vc.py {" ".join(k)}' for k in komutlar), "echo", bekle_]
    return "\n".join(satirlar) + "\n"


def baslatici_dosyalari(hedef_sistem: str) -> dict[str, tuple[str, bool]]:
    """Dosya adı: (içerik, çalıştırılabilir mi)."""
    return {ad + UZANTI[hedef_sistem]: (_baslatici_metni(hedef_sistem, aciklama, komutlar), hedef_sistem != "windows")
            for ad, (aciklama, komutlar) in BASLATICILAR.items()}


def baslaticilar() -> None:
    """Bu bilgisayarın sistemine ait çift tıklanan dosyaları yazar; başka sistemlerinkini kaldırır."""
    yazilan = 0
    for diger in UZANTI:
        for ad, (icerik, calisir) in baslatici_dosyalari(diger).items():
            dosya = KOK / ad
            if diger != sistem():
                dosya.unlink(missing_ok=True)
            elif not dosya.exists() or dosya.read_bytes() != icerik.encode("utf-8"):
                dosya.write_bytes(icerik.encode("utf-8"))
                if calisir:
                    dosya.chmod(0o755)
                yazilan += 1
    durum_ = "yazıldı" if yazilan else "hazır"
    yaz(f"✓ Çift tıklanan dosyalar {durum_} ({', '.join(BASLATICILAR)}; {UZANTI[sistem()]})")


BENI_OKU = "ONCE-BENI-OKU.txt"
PAKET_ACIKLAMASI = """Bu zip bir projedir. Açmak için:

1. Zip'i ayıklayın. Zip'in içinden dosya çalıştırmayın.
   Windows: zip dosyasına sağ tıklayın, "Tümünü ayıkla" deyin.
   macOS: zip dosyasına çift tıklayın; yanında bir klasör oluşur.
2. Claude masaüstü uygulamasını açın. Code sekmesinde yeni bir oturum açın ve klasör olarak ayıkladığınız
   klasörü seçin.
3. Claude'a "Projeyi aç" yazın. Eksik program varsa Claude söyler ve sizin onayınızla kurar.

Claude kullanmıyorsanız klasördeki Projeyi-Ac dosyasına çift tıklayın (Windows'ta .bat, macOS'ta .command,
Linux'ta .sh). macOS dosyanın açılamayacağını söylerse Sistem Ayarları > Gizlilik ve Güvenlik bölümünün altındaki
"Yine de Aç" düğmesine basın ve dosyaya yeniden çift tıklayın.
""".replace("\n", "\r\n")  # Windows'un Not Defteri de satırları doğru gösterir
PAKET_DISI = {"node_modules", "dist", ".vc", "__pycache__", "coverage", ".vc-taslak"}


def paketle() -> None:
    """Projeyi paylaşmak için proje klasörünün yanına zip yapar; büyük klasörler girmez."""
    hedef = KOK.parent / f"{PROJE}-{time.strftime('%Y%m%d-%H%M')}.zip"
    sayi = 0
    hepsi = {ad: deger for s in UZANTI for ad, deger in baslatici_dosyalari(s).items()}
    hepsi[BENI_OKU] = (PAKET_ACIKLAMASI, False)
    atla = {".env", "settings.local.json", ".vc-kurulum.md", *hepsi}
    with zipfile.ZipFile(hedef, "w", zipfile.ZIP_DEFLATED) as paket:
        for klasor, alt_klasorler, dosyalar in os.walk(KOK):
            alt_klasorler[:] = [k for k in alt_klasorler if k not in PAKET_DISI]
            for ad in dosyalar:
                if ad in atla or ad.endswith((".log", ".zip")):
                    continue
                yol = Path(klasor) / ad
                bilgi = zipfile.ZipInfo.from_file(yol, (Path(KOK.name) / yol.relative_to(KOK)).as_posix())
                paket.writestr(bilgi, yol.read_bytes(), zipfile.ZIP_DEFLATED)
                sayi += 1
        for ad, (icerik, calisir) in hepsi.items():
            bilgi = zipfile.ZipInfo(f"{KOK.name}/{ad}", time.localtime()[:6])
            bilgi.external_attr = (0o100755 if calisir else 0o100644) << 16  # macOS ve Linux'ta çift tıklanabilir
            paket.writestr(bilgi, icerik.encode("utf-8"), zipfile.ZIP_DEFLATED)
            sayi += 1
    DURUM.mkdir(exist_ok=True)
    SON_PAKET.write_text(time.strftime("%Y-%m-%d %H:%M") + "\n", encoding="utf-8")
    yaz(f"✓ {sayi} dosya paketlendi: {hedef} ({hedef.stat().st_size / 1e6:.1f} MB)")
    yaz("Alan kişi zip'i açıp kendi sistemine ait Projeyi-Ac dosyasına çift tıklar. Proje geçmişi (.git) pakettedir.")


def _tema(arguman: list[str]) -> None:
    sys.dont_write_bytecode = True  # proje kökünde __pycache__ bırakılmaz
    from vc_tema import main as tema

    if tema(arguman) != 0:
        raise Hata("Tema değiştirilemedi (yukarıdaki iletiye bakın).")


KOMUTLAR = {
    "hazirlik": hazirlik,
    "ac": ac,
    "kapat": kapat,
    "durum": durum,
    "denetle": denetle,
    "tema": lambda *arguman: _tema(list(arguman)),
    "paketle": paketle,
    "baslaticilar": baslaticilar,
}


def _yardim() -> str:
    yerel = TUR == "yerel"
    return (__doc__ or "").format(tur=TUR, yerel_hizli=", ön yüz kod kuralları ve tipler" if yerel else ", bağlantılar",
                                  yerel_tam="; ön yüz testleri ve derlemesi" if yerel else "")


def _pencere_yardimi() -> None:
    if os.environ.get("VC_PENCERE"):
        yaz("\nNe yapacağınızı bilmiyorsanız sorun değil: Claude masaüstü uygulamasında bu proje klasörünü açın ve "
            "\"Projeyi açamıyorum, pencerede hata var\" yazın. Claude nedenini bulur ve düzeltir.")


def main() -> int:
    for akis in (sys.stdout, sys.stderr):
        akis.reconfigure(encoding="utf-8")  # type: ignore[union-attr]
    if sys.version_info < (3, 10):
        yaz(f"Python {platform.python_version()} eski; 3.10 ya da üstü gerekir.\n" + "\n".join(PYTHON_YOK[sistem()]))
        return 1
    if len(sys.argv) < 2 or sys.argv[1] not in KOMUTLAR:
        yaz(_yardim())
        return 0 if len(sys.argv) < 2 else 2
    try:
        KOMUTLAR[sys.argv[1]](*sys.argv[2:])
    except Hata as hata:
        yaz(f"\n{hata}")
        _pencere_yardimi()
        return 1
    except TypeError:
        yaz(_yardim())
        return 2
    except KeyboardInterrupt:
        return 130
    except Exception:  # noqa: BLE001
        if not os.environ.get("VC_PENCERE"):
            raise
        traceback.print_exc()
        _pencere_yardimi()
        return 1
    return 0


if __name__ == "__main__":
    sys.modules["vc"] = sys.modules[__name__]
    sys.exit(main())
