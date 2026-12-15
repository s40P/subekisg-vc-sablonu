#!/usr/bin/env python3
"""Proje komutları: Windows, macOS ve Linux'ta aynı çalışan tek giriş noktası.

    python vc.py hazirlik         bilgisayar projeyi açmaya hazır mı: eksik programı, kapalı Docker'ı, dolu portu söyler;
                                  çift tıklanan dosyaları bu bilgisayarın sistemine göre yazar
    python vc.py ac [--tarayici]  projeyi açar (Docker kapalıysa onu da açar; ilk seferde kalıpları derler), veritabanını günceller,
                                  yerel geliştirme hesabını (yonetici / yerel-gelistirme-parolasi) kurar
    python vc.py kapat            projeyi durdurur (veri kalır)
    python vc.py durum            çalışan parçaları listeler
    python vc.py kayit [parca]    çalışma kayıtlarını izler (backend, frontend, postgres, nginx)
    python vc.py yonetici         yerel hesaptan ayrı bir yönetici hesabı oluşturur ya da parolasını yeniler
    python vc.py sema uret <ad>   modellerdeki değişiklikten veritabanı geçişi üretir
    python vc.py sema uygula      bekleyen geçişleri yerel veritabanına uygular
    python vc.py sema durum       veritabanının hangi geçişte olduğunu gösterir
    python vc.py sema dogrula     geçişlerin modellerle uyumlu ve tek uçlu olduğunu denetler
    python vc.py sozlesme         API sözleşmesini ve ön yüz tiplerini yeniden üretir
    python vc.py yeni alan <PRD>  onaylı belgeden arka uç iskeleti üretir (model, depo, hizmet, uç, testler)
    python vc.py yeni sayfa <PRD> <ad> <rota>   onaylı belgeden liste sayfası, hizmet ve rota üretir
    python vc.py veri             geliştirme için uydurma veriyi yazar (yalnız uydurma veriyle çalışan projede)
    python vc.py bicim            biçimi ve kendiliğinden düzelen kural bulgularını düzeltir (davranış değişmez)
    python vc.py denetle          hızlı denetim: ekip kuralları, biçim, kod kuralları, tipler (saniyeler)
    python vc.py denetle tam      teslim öncesi tam denetim: testler, veritabanı, sözleşme, derleme
    python vc.py sifirla          projeyi durdurur ve yerel veritabanını SİLER (onay ister)
    python vc.py paketle          projeyi paylaşmak için zip yapar (gizli değerler ve büyük klasörler dışarıda)
    python vc.py wsl [hazirla|tasi]   Windows'ta entegrasyon için WSL'i hazırlar ve projeyi oraya taşır
    python vc.py tema [onizle | sec <ana> [yan,yan]]   renk temalarını gösterir; ana ve yan temaları seçer

Terminal kullanmayanlar için proje klasöründe çift tıklanan dosyalar vardır: Projeyi-Ac, Projeyi-Kapat
(Windows'ta .bat, macOS'ta .command, Linux'ta .sh). Git'e girmezler; her bilgisayarda
"python vc.py hazirlik" o bilgisayarın sistemine göre yazar.
Windows'ta "python" yerine "py" yazılabilir. Yalnız Python'un kendi kütüphanesini kullanır; kurulum gerekmez.
Kurum şablonuna entegrasyondan sonra aynı işleri şablonun scripts/ klasöründeki betikler yapar; yerel gizli
değerlerin yeri (app/infra/.data) ve adları şablonla aynıdır.
"""

from __future__ import annotations

import getpass
import os
import platform
import re
import secrets
import shutil
import socket
import subprocess
import sys
import threading
import time
import traceback
import urllib.error
import urllib.request
import webbrowser
import zipfile
from pathlib import Path

KOK = Path(__file__).resolve().parent
ALTYAPI = KOK / "app" / "infra"
GIZLI = ALTYAPI / ".data"
YANITLAR = KOK / ".kt-scaffold" / "answers.yml"
POSTGRES_KALIBI = "postgres:17.10@sha256:7958605b474b3d264a969cb3a123d6aa00ad1e1fe9da8a69984dabb704d93317"


class Hata(Exception):
    """Kullanıcıya iz dökümü olmadan gösterilecek hata."""


def yaz(metin: str = "") -> None:
    print(metin, flush=True)


# ---------- Proje bilgileri ----------

def yanit(anahtar: str) -> str:
    """Proje kaydından (.kt-scaffold/answers.yml) tek satırlık bir değeri okur."""
    for satir in YANITLAR.read_text(encoding="utf-8").splitlines():
        if satir.startswith(f"{anahtar}:"):
            return satir.split(":", 1)[1].strip().strip("'\"")
    raise Hata(f"{YANITLAR.name} içinde '{anahtar}' yok.")


def yerel_ayar(anahtar: str) -> str:
    """Kabuk ortamındaki değer; yoksa Git'in izlemediği app/infra/.env dosyasındaki değer."""
    if os.environ.get(anahtar):
        return os.environ[anahtar]
    dosya = ALTYAPI / ".env"
    if dosya.exists():
        for satir in dosya.read_text(encoding="utf-8").splitlines():
            m = re.match(rf"\s*(?:export\s+)?{re.escape(anahtar)}=(.*)$", satir)
            if m:
                return m.group(1).strip().strip("'\"")
    return ""


def proje_adi() -> str:
    ad = yerel_ayar("COMPOSE_PROJECT_NAME") or yanit("product_slug")
    if not re.fullmatch(r"[a-z0-9]([a-z0-9-]*[a-z0-9])?", ad):
        raise Hata("Proje adı yalnız küçük harf, rakam ve kısa çizgi içerebilir (COMPOSE_PROJECT_NAME).")
    return ad


def adres() -> str:
    return f"http://localhost:{yerel_ayar('APP_HTTP_PORT') or '8080'}"


# ---------- Yerel gizli değerler ----------

def _openssl() -> list[str] | None:
    yol = shutil.which("openssl")
    if not yol and (git := shutil.which("git")):
        # Git for Windows kendi openssl'ini getirir: <Git>\usr\bin ya da <Git>\mingw64\bin
        for aday in ("usr/bin/openssl.exe", "mingw64/bin/openssl.exe"):
            if (Path(git).resolve().parent.parent / aday).exists():
                yol = str(Path(git).resolve().parent.parent / aday)
                break
    return [yol] if yol else None


def _imza_anahtari() -> str:
    """Oturum imzası için tek kullanımlık yerel anahtar (ES256). openssl yoksa veritabanı kalıbındaki kullanılır."""
    komut = ["ecparam", "-name", "prime256v1", "-genkey", "-noout"]
    on_ek = _openssl() or ["docker", "run", "--rm", yerel_ayar("POSTGRES_IMAGE") or POSTGRES_KALIBI, "openssl"]
    sonuc = subprocess.run(on_ek + komut, capture_output=True, text=True)
    if sonuc.returncode != 0 or "PRIVATE KEY" not in sonuc.stdout:
        raise Hata("Yerel imza anahtarı üretilemedi (openssl bulunamadı ve Docker ile de üretilemedi).")
    return sonuc.stdout.replace("\r\n", "\n")


def gizli_degerler() -> dict[str, str]:
    """Yerel veritabanı parolası ve imza anahtarı: ilk kullanımda üretilir, Git'in izlemediği klasörde durur."""
    GIZLI.mkdir(parents=True, exist_ok=True)
    dosyalar = {
        "JWT_PRIVATE_KEY": (GIZLI / "dev-jwt-signing-key.pem", _imza_anahtari),
        "POSTGRES_PASSWORD": (GIZLI / "postgres-password", lambda: secrets.token_hex(32) + "\n"),
        "REDIS_PASSWORD": (GIZLI / "redis-password", lambda: secrets.token_hex(32) + "\n"),
    }
    degerler: dict[str, str] = {}
    for ad, (dosya, uret) in dosyalar.items():
        if yerel_ayar(ad):  # kullanıcı kendi değerini verdiyse ona dokunulmaz
            continue
        if not dosya.exists() or dosya.stat().st_size == 0:
            dosya.write_bytes(uret().encode("ascii"))  # her sistemde LF
            os.chmod(dosya, 0o600)
        degerler[ad] = dosya.read_text(encoding="ascii").strip("\n") if ad != "JWT_PRIVATE_KEY" else dosya.read_text(encoding="ascii")
    return degerler


# ---------- Docker ----------

_docker = {"hazir": False}


def compose(*arguman: str, girdi: bytes | None = None, yakala: bool = False, sessiz: bool = False) -> subprocess.CompletedProcess[bytes]:
    if not shutil.which("docker"):
        raise Hata("Projeyi çalıştıran yardımcı program (Docker) kurulu değil. Claude'a \"eksik programları kur\" "
                   "deyin ya da Projeyi-Ac dosyasına çift tıklayın.")
    if not _docker["hazir"]:  # süreç başına bir kez denetlenir; kapalıysa kullanıcıya iş bırakmadan açılır
        if not (_docker_acik() or _docker_baslat()):
            raise Hata(_docker_kapali_nedeni())
        _docker["hazir"] = True
    komut =["docker", "compose", "--project-directory", str(ALTYAPI), "-p", proje_adi(),
             "-f", str(ALTYAPI / "docker-compose.local.yml"), *arguman]
    ortam = {**os.environ, **gizli_degerler()}
    # Windows'ta Docker dosya değişikliğini uygulamaya bildirmez; orada dosyalar düzenli aralıkla yoklanır
    ortam.setdefault("WATCH_POLLING", "true" if os.name == "nt" else "false")
    if yakala:  # çıktı veri olarak kullanılır: standart çıktı ve hata ayrı tutulur
        return subprocess.run(komut, env=ortam, input=girdi, capture_output=True)
    if sessiz:  # çıktı yalnız adım kalırsa gösterilmek üzere tek akışta, sırası bozulmadan toplanır
        return _sessiz_calistir(komut, ortam, girdi)
    return subprocess.run(komut, env=ortam, input=girdi)


NABIZ_SANIYE = 30


def _sessiz_calistir(komut: list[str], ortam: dict[str, str], girdi: bytes | None) -> subprocess.CompletedProcess[bytes]:
    """Çıktıyı toplar. Adım uzun sürerse (ilk açılışta kalıp derlemesi dakikalar sürer) pencere donmuş görünmesin
    diye arada bir kısa bir satır yazar; terminal bilmeyen kullanıcı aksi hâlde pencereyi kapatır."""
    surec = subprocess.Popen(komut, env=ortam, stdin=subprocess.PIPE if girdi is not None else None,
                             stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    toplanan: list[bytes] = []
    okuyucu = threading.Thread(target=lambda: toplanan.append(surec.communicate(girdi)[0] or b""), daemon=True)
    okuyucu.start()
    baslangic = time.monotonic()
    try:
        while okuyucu.join(NABIZ_SANIYE) or okuyucu.is_alive():
            dakika = int((time.monotonic() - baslangic) // 60) + 1
            yaz(f"  Sürüyor ({dakika}. dakika); bilgisayar çalışıyor, pencereyi kapatmayın...")
    except KeyboardInterrupt:
        surec.terminate()
        raise
    return subprocess.CompletedProcess(komut, surec.returncode, b"".join(toplanan))


def calistir(*arguman: str, **secenek) -> None:
    if compose(*arguman, **secenek).returncode != 0:
        raise Hata("Komut hata verdi (yukarıdaki iletiye bakın).")


def parcada(parca: str, komut: str, ortam: dict[str, str] | None = None, **secenek) -> subprocess.CompletedProcess[bytes]:
    """Çalışan bir parçanın (backend / frontend / postgres) içinde kabuk komutu çalıştırır."""
    # Renk kodları kapalı: çıktı okunurken (asistan dahil) boşa yer kaplamaz
    renksiz = {"NO_COLOR": "1", "FORCE_COLOR": "0", **(ortam or {})}
    kullanici: list[str] = []
    if sistem() == "linux" and parca == "backend":
        # Linux'ta bağlanan proje klasörü bilgisayardaki kullanıcıya aittir; kabın kendi kullanıcısı oraya
        # yazamaz. Biçim, geçiş ve önbellek dosyalarını yazan komutlar bu yüzden aynı kullanıcıyla çalışır.
        kullanici = ["-u", f"{os.getuid()}:{os.getgid()}"]  # type: ignore[attr-defined]
        renksiz.setdefault("HOME", "/tmp")
    ek = [x for ad, deger in renksiz.items() for x in ("-e", f"{ad}={deger}")]
    return compose("exec", "-T", *kullanici, *ek, parca, "sh", "-lc", komut, **secenek)


def adim(ad: str, sonuc: subprocess.CompletedProcess[bytes], satir: int = 80) -> None:
    """Geçen adımı tek satırla yazar; kalan adımın toplanmış çıktısının yalnız son kısmını gösterir."""
    cikti = re.sub(r"\x1b\[[0-9;]*[A-Za-z]", "", (sonuc.stdout or b"").decode("utf-8", "replace")).strip()
    if sonuc.returncode != 0:
        satirlar = cikti.splitlines()
        if len(satirlar) > satir:
            yaz(f"(çıktının ilk {len(satirlar) - satir} satırı atlandı)")
        if satirlar:
            yaz("\n".join(satirlar[-satir:]))
        if re.search(r"CERTIFICATE_VERIFY_FAILED|SELF_SIGNED_CERT_IN_CHAIN|self[- ]signed certificate|"
                     r"UNABLE_TO_GET_ISSUER_CERT", cikti):
            raise Hata(f"✗ {ad}: bağlı olunan ağ, paketlerin indirilmesini engelliyor (güvenli bağlantıları "
                       "denetleyen bir kurum ağı olabilir). Bilgisayarı ev ya da mobil ağa bağlayıp yeniden deneyin.")
        raise Hata(f"✗ {ad}")
    gecen = re.findall(r"(\d+) passed", cikti)
    yaz(f"✓ {ad}" + (f" ({gecen[-1]} test geçti)" if gecen else ""))


def hazir_mi(yol: str) -> bool:
    try:
        with urllib.request.urlopen(adres().replace("localhost", "127.0.0.1") + yanit("api_prefix") + yol, timeout=3) as yanit_:
            return yanit_.status == 200
    except (urllib.error.URLError, OSError):
        return False


def bekle(kosul, saniye: int, ne: str) -> None:
    bitis = time.monotonic() + saniye
    while time.monotonic() < bitis:
        if kosul():
            return
        time.sleep(2)
    raise Hata(f"{ne} {saniye} saniyede hazır olmadı. 'python vc.py kayit backend' ile nedenine bakın.")


# ---------- Komutlar ----------

def sistem() -> str:
    """Bu bilgisayarın sistemi: windows, mac ya da linux."""
    if os.name == "nt":
        return "windows"
    return "mac" if sys.platform == "darwin" else "linux"


WSL_ICINDE = sistem() == "linux" and "microsoft" in platform.release().lower()
# Komut taslağın iskeletinde çalışıyorsa (proje kurulmadan önceki hazırlık) port ve başlatıcı adımları atlanır
TASLAKTA = (KOK.parent / "SURUM").is_file() and (KOK.parent / "standart").is_dir()

KURULUM = {  # eksik programın kurulum yolu: Windows'ta winget, macOS'ta resmî kurulum, Linux'ta paket yöneticisi
    "git": {
        "windows": "winget install --id Git.Git -e",
        "mac": "xcode-select --install",
        "linux": "sudo apt install git (Fedora: sudo dnf install git)",
    },
    "docker": {
        "windows": "winget install --id Docker.DockerDesktop -e (kurulumdan sonra bilgisayarı yeniden başlatın)",
        "mac": "https://www.docker.com/products/docker-desktop/ adresinden Docker Desktop'ı indirip kurun",
        "linux": ("Docker Desktop'ta Settings > Resources > WSL integration altında bu dağıtımı açın" if WSL_ICINDE else
                  "curl -fsSL https://get.docker.com | sudo sh && sudo usermod -aG docker $USER, sonra oturumu "
                  "kapatıp açın (ayrıntı: https://docs.docker.com/engine/install/)"),
    },
}


def _kurulum(program: str) -> str:
    return KURULUM[program][sistem()]


def _docker_acik() -> bool:
    return subprocess.run(["docker", "info"], capture_output=True).returncode == 0


def _docker_kapali_nedeni() -> str:
    if WSL_ICINDE:
        return f"Docker bu WSL dağıtımında çalışmıyor. {_kurulum('docker')}."
    if sistem() != "linux":
        return ("Projeyi çalıştıran yardımcı program (Docker Desktop) açılamadı. Başlat menüsünden ya da "
                "Uygulamalar'dan Docker Desktop'ı açın; ilk açılışta lisans ekranını onaylayın, hesap açmanız "
                "gerekmez (\"Skip\" deyin). Bir hata penceresi çıkarsa \"Reset to factory defaults\" düğmesine "
                "basmayın, Docker'daki her şeyi siler: \"Quit\" deyip Docker Desktop'ı yeniden açmanız yeterli. "
                "Sonra yeniden deneyin.")
    hata = subprocess.run(["docker", "info"], capture_output=True, text=True).stderr.lower()
    if "permission denied" in hata:
        return ("Kullanıcınızın Docker'ı kullanma izni yok: sudo usermod -aG docker $USER, sonra oturumu "
                "kapatıp açın.")
    return ("Projeyi çalıştıran yardımcı program (Docker) kapalı. Açmak için kendi terminalinizde şunu çalıştırın: "
            "sudo systemctl enable --now docker")


def _eklenti_eksik(eklentiler: list[str]) -> str:
    """Kalıplar Docker Compose ve Buildx eklentisiyle derlenir; Linux'un kendi Docker paketi ikisini de getirmeyebilir."""
    adlar = " ve ".join(e.capitalize() for e in eklentiler)
    if sistem() != "linux" or WSL_ICINDE:
        return f"Docker'ın {adlar} eklentisi yok; Docker Desktop'ı güncelleyin."
    return (f"Docker'ın {adlar} eklentisi yok. Kurmak için: sudo apt install docker-compose-v2 docker-buildx "
            "(Docker'ın kendi deposundan kurulduysa: docker-compose-plugin docker-buildx-plugin)")


def _docker_baslat() -> bool:
    """Docker Desktop kurulu ama kapalıysa açar; hazır olmasını en çok iki dakika bekler."""
    if os.name == "nt":
        uygulama = Path(os.environ.get("ProgramFiles", r"C:\Program Files")) / "Docker" / "Docker" / "Docker Desktop.exe"
        if not uygulama.exists():
            return False
        # Başlat menüsünden açılmış gibi Windows kabuğu açar: Docker bu komutun alt işlemi olmaz, komut bitince
        # onunla birlikte kapanmaz. explorer.exe her zaman 1 döndürdüğü için sonucuna bakılmaz; hazır olması aşağıda beklenir.
        kabuk = Path(os.environ.get("SystemRoot", r"C:\Windows")) / "explorer.exe"
        subprocess.Popen([str(kabuk), str(uygulama)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    elif sys.platform == "darwin":
        if subprocess.run(["open", "-a", "Docker"], capture_output=True).returncode != 0:
            return False
    else:  # Linux'ta Docker bir sistem hizmetidir; açmak yönetici parolası ister
        return False
    yaz("  Projeyi çalıştıran yardımcı program (Docker Desktop) açılıyor; iki dakikaya kadar sürebilir...")
    bitis = time.monotonic() + 120
    while time.monotonic() < bitis:
        if _docker_acik():
            return True
        time.sleep(3)
    return False


def _port_dolu(port: int) -> bool:
    with socket.socket() as baglanti:
        baglanti.settimeout(0.5)
        if baglanti.connect_ex(("127.0.0.1", port)) == 0:
            return True
    with socket.socket() as dinleyici:
        try:
            dinleyici.bind(("127.0.0.1", port))
        except OSError:
            return True
    return False


def _yerel_ayar_yaz(anahtar: str, deger: str) -> None:
    """Git'in izlemediği app/infra/.env dosyasında tek bir değeri yazar; diğer satırlara dokunmaz."""
    dosya = ALTYAPI / ".env"
    satirlar = dosya.read_text(encoding="utf-8").splitlines() if dosya.exists() else []
    satirlar = [s for s in satirlar if not re.match(rf"\s*(?:export\s+)?{re.escape(anahtar)}=", s)]
    dosya.write_text("\n".join([*satirlar, f"{anahtar}={deger}"]) + "\n", encoding="utf-8")


def _port_hazirla() -> None:
    port = int(yerel_ayar("APP_HTTP_PORT") or "8080")
    calisan = subprocess.run(["docker", "ps", "-q", "--filter", f"label=com.docker.compose.project={proje_adi()}"],
                             capture_output=True, text=True).stdout.strip()
    if calisan or not _port_dolu(port):
        yaz(f"✓ Port {port} " + ("bu projede açık" if calisan else "boş"))
        return
    yeni = next((p for p in range(port + 1, port + 50) if not _port_dolu(p)), None)
    if yeni is None:
        raise Hata(f"{port} ve sonraki 49 port dolu. Açık uygulamaları kapatıp yeniden deneyin.")
    _yerel_ayar_yaz("APP_HTTP_PORT", str(yeni))
    yaz(f"✓ Port {port} başka bir uygulamada; bu proje {yeni} portunu kullanacak (app/infra/.env)")


def hazirlik() -> None:
    """Bilgisayarın projeyi açmaya hazır olup olmadığını denetler; eksikleri sade dille ve kurulum yoluyla söyler."""
    eksik: list[str] = []
    yaz(f"✓ Python {platform.python_version()}")
    if shutil.which("git"):
        yaz("✓ Git")
    else:
        eksik.append(f"Git kurulu değil. Kurmak için: {_kurulum('git')}")
    if not shutil.which("docker"):
        eksik.append(f"Projeyi çalıştıran yardımcı program (Docker) kurulu değil. Kurmak için: {_kurulum('docker')}")
    elif _docker_acik() or _docker_baslat():
        yaz("✓ Projeyi çalıştıran yardımcı program (Docker) açık")
        eklenti_yok = [ad for ad in ("compose", "buildx")
                       if subprocess.run(["docker", ad, "version"], capture_output=True).returncode != 0]
        if eklenti_yok:
            eksik.append(_eklenti_eksik(eklenti_yok))
        elif not TASLAKTA:
            _port_hazirla()
    else:
        eksik.append(_docker_kapali_nedeni())
    bos = shutil.disk_usage(KOK).free / 1e9
    yaz(f"✓ Diskte {bos:.0f} GB boş yer" if bos >= 10 else f"! Diskte {bos:.0f} GB boş yer var; en az 10 GB önerilir.")
    if not TASLAKTA:
        baslaticilar()
    if eksik:
        yaz("\nEksikler:\n" + "\n".join(f"  - {e}" for e in eksik))
        raise Hata("Eksikler giderilince yeniden deneyin. Claude'a \"eksik programları kur\" diyebilirsiniz: kurulumu "
                   "sizin onayınızla başlatır, bilgisayarın izin penceresini siz onaylarsınız.")
    yaz("\nBilgisayar hazır.")


def ac(secenek: str = "") -> None:
    if secenek not in ("", "--tarayici"):
        raise Hata("Kullanım: python vc.py ac [--tarayici]")
    yaz("Proje açılıyor (ilk açılış birkaç dakika sürer, sonrakiler hızlıdır)...")
    adim("Uygulamanın açılışı", compose("up", "-d", "--build", sessiz=True))
    bekle(lambda: parcada("backend", "alembic upgrade head", sessiz=True).returncode == 0, 120, "Veritabanı")
    bekle(lambda: hazir_mi("/readiness"), 120, "Sunucu")
    _yerel_yonetici()
    yaz(f"\nHazır: {adres()}\nGiriş: kullanıcı adı {YEREL_YONETICI[0]}, parola {YEREL_YONETICI[1]} "
        "(yalnız bu bilgisayardaki deneme hesabı)")
    if secenek == "--tarayici":
        webbrowser.open(adres())


# Yerel geliştirme hesabı. Gizli değildir: yalnız bu bilgisayarda, geliştirme ortamında (docker-compose.local.yml)
# çalışan veritabanında kurulur; canlı ortam kurum şablonuyla kendi hesaplarını kurar. Giriş ekranı aynı değeri
# app/frontend/src/lib/yerelHesap.ts dosyasından gösterir; biri değişirse öteki de değişir. Parola kurum şablonunun
# kuralına uyar: en az 15 karakter, kullanıcı adını ve e-postanın @ öncesini içermez.
YEREL_YONETICI = ("yonetici", "yerel-gelistirme-parolasi")
PAROLA_KURALI = "Parola en az 15 karakter olmalı ve kullanıcı adını içermemeli (örneğin dört kelimelik bir cümle)."


def _yerel_yonetici() -> None:
    """Yerel hesabı her açılışta kurar ya da parolasını bilinen değere döndürür."""
    kullanici, parola = YEREL_YONETICI
    sonuc = compose("exec", "-T", "backend", "python", "-m", "app.scripts.create_super_admin",
                    "--username", kullanici, "--email", f"{kullanici}@example.invalid", "--password-stdin",
                    girdi=(parola + "\n").encode(), sessiz=True)
    adim("Yerel geliştirme hesabı hazır", sonuc)


def yonetici() -> None:
    on_ek = yanit("env_prefix")
    yaz(f"Projeye girmek için ayrı hesap gerekmez: {YEREL_YONETICI[0]} / {YEREL_YONETICI[1]}.\n"
        f"Bu komut ayrı bir yönetici hesabı içindir. {PAROLA_KURALI}")
    # Otomatik denemeler adı ve parolayı ortamdan verebilir (<ÖNEK>SUPER_ADMIN_USER / _PASS); yoksa sorulur
    kullanici = os.environ.get(f"{on_ek}SUPER_ADMIN_USER") or input("Yönetici kullanıcı adı: ").strip()
    parola = os.environ.get(f"{on_ek}SUPER_ADMIN_PASS") or getpass.getpass("Parola (yazarken görünmez): ")
    if not kullanici or not parola:
        raise Hata("Kullanıcı adı ve parola boş olamaz.")
    sonuc = compose("exec", "-T", "-e", f"{on_ek}BOOTSTRAP_SUPER_ADMIN_USERNAME={kullanici}", "backend",
                    "python", "-m", "app.scripts.create_super_admin", "--password-stdin", girdi=(parola + "\n").encode())
    adim("Yönetici hesabı hazır" if sonuc.returncode == 0 else f"Yönetici hesabı oluşturulamadı. {PAROLA_KURALI}", sonuc)


def sema(islem: str = "durum", ad: str = "degisiklik") -> None:
    komutlar = {
        "uret": f"alembic revision --autogenerate -m '{re.sub(r'[^a-z0-9_]', '_', ad.lower())}'",
        "uygula": "alembic upgrade head",
        "durum": "alembic current",
        "dogrula": "alembic check && alembic heads && alembic current --check-heads",
    }
    if islem not in komutlar:
        raise Hata("Kullanım: python vc.py sema uret <ad> | uygula | durum | dogrula")
    sessiz = islem in ("uret", "uygula")  # Alembic'in ayrıntı kayıtları yerine yalnız önemli satırlar yazılır
    sonuc = parcada("backend", komutlar[islem], sessiz=sessiz)
    if sessiz and sonuc.returncode == 0:
        for satir in (sonuc.stdout or b"").decode("utf-8", "replace").splitlines():
            if re.search(r"Detected|Generating|Running upgrade|No changes", satir):
                yaz("  " + satir.split("] ", 1)[-1].strip())
    adim(f"Şema: {islem}", sonuc)
    if islem == "uret":
        yaz("Üretilen geçişi schema/alembic/versions altında okuyun; silme ve tip dönüşümü varsa veri kaybını kontrol edin.")


def _sozlesme_uret() -> tuple[Path, bytes, Path, bytes]:
    sozlesme = KOK / "specs" / "openapi" / f"{yanit('product_slug')}-api.yaml"
    tipler = KOK / "app" / "frontend" / "src" / "types" / "api.d.ts"
    s = parcada("backend", "python -m app.scripts.export_openapi --output /tmp/vc-openapi >/dev/null && cat /tmp/vc-openapi; rm -f /tmp/vc-openapi", yakala=True)
    if s.returncode != 0 or not s.stdout:
        raise Hata("API sözleşmesi üretilemedi: " + s.stderr.decode("utf-8", "replace")[-400:])
    t = parcada("frontend", "./node_modules/.bin/openapi-typescript /dev/stdin", girdi=s.stdout, yakala=True)
    if t.returncode != 0 or not t.stdout:
        raise Hata("Ön yüz tipleri üretilemedi: " + t.stderr.decode("utf-8", "replace")[-400:])
    return sozlesme, s.stdout, tipler, t.stdout


def sozlesme() -> None:
    for dosya, icerik in zip(*[iter(_sozlesme_uret())] * 2):
        dosya.write_bytes(icerik)
        yaz(f"✓ {dosya.relative_to(KOK).as_posix()}")


def _sozlesme_guncel() -> subprocess.CompletedProcess[bytes]:
    s_dosya, s_yeni, t_dosya, t_yeni = _sozlesme_uret()
    eski = [d.read_bytes().replace(b"\r\n", b"\n") if d.exists() else b"" for d in (s_dosya, t_dosya)]
    guncel = eski == [s_yeni, t_yeni]
    if not guncel:
        yaz("  API değişmiş ama kayıtlı sözleşme eski: 'python vc.py sozlesme' çalıştırın.")
    return subprocess.CompletedProcess([], 0 if guncel else 1)


def denetle(kapsam: str = "hizli") -> None:
    if kapsam not in ("hizli", "tam"):
        raise Hata("Kullanım: python vc.py denetle [hizli|tam]")
    # Windows'ta Docker bütün dosyaları "çalıştırılabilir" gösterir; bu yüzden yalnız orada EXE002 kuralı atlanır
    ruff = "ruff check app tests" + (" --ignore EXE002" if os.name == "nt" else "")
    kurallar = KOK / ".claude" / "hooks" / "vc-duzenleme.py"  # asistanın düzenleme kancasıyla aynı tarama
    if kurallar.exists():
        adim("Ekip kuralları (renk, ölçü, katman, SQL, fonksiyon boyu)",
             subprocess.run([sys.executable, str(kurallar), "--tum"], stdout=subprocess.PIPE, stderr=subprocess.STDOUT))
    try:
        adim("Arka uç: biçim, kod kuralları, tipler",
             parcada("backend", f"{ruff} && black --check app tests && isort --check-only app tests && mypy app", sessiz=True))
        adim("Ön yüz: kod kuralları ve tipler", parcada("frontend", "npm run -s lint && npm run -s typecheck", sessiz=True))
    except Hata:
        yaz("Biçim ve kendiliğinden düzelen kural bulguları için elle düzeltme yapma: python vc.py bicim")
        raise
    if kapsam == "hizli":
        yaz("\nHızlı denetim geçti. Teslimden önce: python vc.py denetle tam")
        return
    on_ek, deneme = yanit("env_prefix"), f"{yanit('product_slug').replace('-', '_')[:28]}_vc_{os.getpid()}_test"
    sql = lambda s: compose("exec", "-T", "postgres", "psql", "-v", "ON_ERROR_STOP=1", "-U", "app", "-d", "postgres", "-c", s, sessiz=True)
    # Testler yapılandırılmış veritabanına dokunmaz: tek kullanımlık bir deneme veritabanı açılır, sonunda silinir
    gecici = {"VC_DENEME_DB": deneme, "RUN_POSTGRES_INTEGRATION": "1"}
    yonlendir = f'export {on_ek}DATABASE_URL="${{{on_ek}DATABASE_URL%/*}}/$VC_DENEME_DB"; '
    adim("Deneme veritabanı açıldı", sql(f'CREATE DATABASE "{deneme}";'))
    try:
        adim("Geçişler deneme veritabanına uygulandı", parcada("backend", yonlendir + "alembic upgrade head", gecici, sessiz=True))
        adim("Arka uç testleri (gerçek PostgreSQL ile)",
             parcada("backend", yonlendir + "pytest -q --tb=short", gecici, sessiz=True))
        adim("Şema ile modeller uyumlu",
             parcada("backend", yonlendir + "alembic check && alembic current --check-heads", gecici, sessiz=True))
    finally:
        sql(f'DROP DATABASE IF EXISTS "{deneme}" WITH (FORCE);')
    adim("API sözleşmesi ve ön yüz tipleri güncel", _sozlesme_guncel())
    adim("Ön yüz derlemesi", parcada("frontend", "npm run -s build", sessiz=True))
    adim("Ön yüz testleri", parcada("frontend", "npm test --silent", sessiz=True))
    yaz("\nTam denetim geçti.")


def veri() -> None:
    """Geliştirme için uydurma veriyi yazar (app/backend/app/scripts/uydurma_veri.py; bkz. /vc-veri)."""
    if not (KOK / "app" / "backend" / "app" / "scripts" / "uydurma_veri.py").exists():
        raise Hata("Uydurma veri üreticisi yok. Kurmak için asistandan isteyin (/vc-veri).")
    adim("Uydurma veri yazıldı", parcada("backend", "python -m app.scripts.uydurma_veri"))


def bicim() -> None:
    """Biçimi ve aracın güvenli saydığı kural düzeltmelerini uygular; davranışı değiştirmez."""
    adim("Arka uç biçimi düzeltildi",
         parcada("backend", "ruff check --fix -q app tests; black -q app tests && isort -q app tests", sessiz=True))
    adim("Ön yüz biçimi düzeltildi", parcada("frontend", "npm run -s lint -- --fix >/dev/null; exit 0", sessiz=True))
    yaz("Kalan bulgular elle düzeltilir: python vc.py denetle")


def sifirla() -> None:
    ad = proje_adi()
    yaz(f"Bu işlem '{ad}' projesinin YEREL veritabanını ve içindeki bütün veriyi kalıcı olarak siler.")
    if input(f"Onaylamak için proje adını yazın ({ad}): ").strip() != ad:
        raise Hata("Vazgeçildi; hiçbir şey silinmedi.")
    adim("Proje durduruldu", compose("down", "-v", sessiz=True))
    yaz("Yerel veritabanı silindi. Yeniden başlamak için: python vc.py ac")


# ---------- Çift tıklanan dosyalar ----------

BASLATICILAR = {  # ad: (açıklama, sırayla çalışan vc.py komutları; biri hata verirse sonrakiler çalışmaz)
    "Projeyi-Ac": ("Projeyi açar: önce bilgisayarı denetler, sonra uygulamayı başlatıp tarayıcıda açar.",
                   [["hazirlik"], ["ac", "--tarayici"]]),
    "Projeyi-Kapat": ("Projeyi durdurur; veri silinmez.", [["kapat"]]),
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
    durum = "yazıldı" if yazilan else "hazır"
    yaz(f"✓ Çift tıklanan dosyalar {durum} ({', '.join(BASLATICILAR)}; {UZANTI[sistem()]})")


BENI_OKU = "ONCE-BENI-OKU.txt"
SON_PAKET = GIZLI / "son-paket"  # son paketin zamanı; oturum notu yedek eskiyince hatırlatır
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


PAKET_DISI = {"node_modules", "dist", ".data", "__pycache__", ".venv", ".pytest_cache", ".mypy_cache", ".ruff_cache",
              "test-results", "playwright-report", "coverage", ".vc-taslak"}


def paketle() -> None:
    """Projeyi paylaşmak için proje klasörünün yanına zip yapar; gizli değerler ve büyük klasörler girmez."""
    hedef = KOK.parent / f"{yanit('product_slug')}-{time.strftime('%Y%m%d-%H%M')}.zip"
    sayi = 0
    # Alan kişinin sistemi bilinmez: çift tıklanan dosyaların üç sistem için olanı da pakete yazılır
    hepsi = {ad: deger for s in UZANTI for ad, deger in baslatici_dosyalari(s).items()}
    hepsi[BENI_OKU] = (PAKET_ACIKLAMASI, False)  # zip'i alan kişinin ilk açacağı dosya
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
    GIZLI.mkdir(parents=True, exist_ok=True)
    SON_PAKET.write_text(time.strftime("%Y-%m-%d %H:%M") + "\n", encoding="utf-8")  # oturum notu yedeği hatırlatır
    yaz(f"✓ {sayi} dosya paketlendi: {hedef} ({hedef.stat().st_size / 1e6:.1f} MB)")
    yaz("Pakette gizli değerler (app/infra/.data, .env) ve yerel veritabanı yok. Alan kişi zip'i açıp kendi sistemine "
        "ait Projeyi-Ac dosyasına çift tıklar; yerel geliştirme hesabıyla girer. Proje geçmişi (.git) pakettedir.")


KOMUTLAR = {
    "hazirlik": hazirlik,
    "paketle": paketle,
    "ac": ac,
    "kapat": lambda: adim("Proje durduruldu (veri yerinde duruyor)", compose("down", sessiz=True)),
    "durum": lambda: calistir("ps"),
    # Terminalde canlı izler; asistan gibi terminal dışından çağrılınca son satırları verip biter
    "kayit": lambda *parca: calistir("logs", *(["-f"] if sys.stdout.isatty() else []), "--tail", "100", *parca),
    "yonetici": yonetici,
    "sema": sema,
    "sozlesme": sozlesme,
    "denetle": denetle,
    "sifirla": sifirla,
    "bicim": bicim,
    "veri": veri,
    "yeni": lambda *arguman: _yeni(list(arguman)),
    "baslaticilar": baslaticilar,
    "wsl": lambda *arguman: _wsl(list(arguman)),
    "tema": lambda *arguman: _tema(list(arguman)),
}


def _tema(arguman: list[str]) -> None:
    sys.dont_write_bytecode = True  # proje kökünde __pycache__ bırakılmaz
    from vc_tema import main as tema  # tema aracı ayrı dosyadadır; Docker'sız proje türlerinde de aynıdır

    if tema(arguman) != 0:
        raise Hata("Tema değiştirilemedi (yukarıdaki iletiye bakın).")


def _wsl(arguman: list[str]) -> None:
    sys.dont_write_bytecode = True  # proje kökünde __pycache__ bırakılmaz
    from vc_wsl import main as wsl  # yalnız entegrasyonda gerekir; ayrı dosyadadır

    wsl(arguman)


def _yeni(arguman: list[str]) -> None:
    sys.dont_write_bytecode = True  # proje kökünde __pycache__ bırakılmaz
    from vc_uret import main as uret  # kod üretici ayrı dosyadadır; yalnız gerekince yüklenir

    if uret(arguman) != 0:
        raise Hata("Kod üretilemedi (yukarıdaki iletiye bakın).")
    if "-h" in arguman or "--help" in arguman:
        return
    # Şablonun ürettiği kayıt satırları güncel biçim kurallarına uymayabilir; uygulama açıksa hemen düzeltilir
    try:
        acik = bool(compose("ps", "-q", "backend", yakala=True).stdout.strip())
    except Hata:
        acik = False
    if acik:
        yaz("")
        bicim()
    else:
        yaz("\nUygulama açık değil; açınca biçim için: python vc.py bicim")


def main() -> int:
    for akis in (sys.stdout, sys.stderr):
        akis.reconfigure(encoding="utf-8")  # type: ignore[union-attr]
    if sys.version_info < (3, 10):  # macOS'un hazır gelen python3'ü 3.9'dur; komutlar onunla yarıda kalır
        yaz(f"Python {platform.python_version()} eski; 3.10 ya da üstü gerekir.\n" + "\n".join(PYTHON_YOK[sistem()]))
        return 1
    if len(sys.argv) < 2 or sys.argv[1] not in KOMUTLAR:
        yaz(__doc__ or "")
        return 0 if len(sys.argv) < 2 else 2
    try:
        KOMUTLAR[sys.argv[1]](*sys.argv[2:])
    except Hata as hata:
        yaz(f"\n{hata}")
        _pencere_yardimi()
        return 1
    except TypeError:
        yaz(__doc__ or "")
        return 2
    except KeyboardInterrupt:
        return 130
    except Exception:  # noqa: BLE001  (çift tıklanan pencerede beklenmeyen hata da yönlendirmesiz kalmasın)
        if not os.environ.get("VC_PENCERE"):
            raise
        traceback.print_exc()
        _pencere_yardimi()
        return 1
    return 0


def _pencere_yardimi() -> None:
    """Komut çift tıklanan dosyadan çalıştıysa kullanıcı pencerede yalnızdır; yukarıdaki teknik ileti onun için
    değildir. Ne yapacağını sade dille söyler; ayrıntı Claude okusun diye yukarıda kalır."""
    if os.environ.get("VC_PENCERE"):
        yaz("\nNe yapacağınızı bilmiyorsanız sorun değil: Claude masaüstü uygulamasında bu proje klasörünü açın ve "
            "\"Projeyi açamıyorum, pencerede hata var\" yazın. Claude nedenini bulur ve düzeltir.")


if __name__ == "__main__":
    # Yardımcı dosyalar (vc_wsl.py) "import vc" ile bu modülü alır; ikinci kopya yüklenmez, Hata sınıfı tek kalır
    sys.modules["vc"] = sys.modules[__name__]
    sys.exit(main())
