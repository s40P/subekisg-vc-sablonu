#!/usr/bin/env python3
"""Taslaktan yeni bir proje klasörü kurar.

    python araclar/yeni_proje.py --hedef D:\\Projeler\\kredi-izleme --ad "Kredi İzleme Panosu" \
        --kisa-ad kredi-izleme --alan kredi-analizi --on-ek KREDI_ --kategori dashboard \
        --amac "Şube kredi başvurularının günlük izlenmesi" --tur tam --tema lacivert --yan-tema gece

Eksik bırakılan değerler sorulur. Araç projenin türüne göre gereken parçaları kopyalar (turler/README.md):
tam türde iskeletin hepsi; yerel türde Docker'sız, giriş ekranı olmayan ön yüz; statik türde yalnız HTML, CSS ve
JavaScript. Sonra örnek adları projenin adlarıyla değiştirir, seçilen ana temayı ve yan temaları yazar, kategori
kılavuzlarını ve ekip standardını projenin docs/ klasörüne koyar, çift tıklanan dosyaları bu bilgisayarın
sistemine göre yazar. Yalnız Python'un kendi kütüphanesini kullanır.

Hedef klasör boş olmalıdır; yalnız kurulumun kendi dosyaları bulunabilir (KURULUMA_AIT): paylaşılan kurulum
talimatı (CLAUDE.md), taslağın geçici kopyası (.vc-taslak), kurulum notları (.vc-kurulum.md), taslağın zip'i,
Claude'un yerel izin ayarı (.claude/settings.local.json) ve işletim sisteminin klasöre kendiliğinden koyduğu gizli
dosyalar (.DS_Store, Thumbs.db, desktop.ini). Başka bir şey varsa yazmaz.

Değerler komut satırından verilir. Geçersiz değer, araç terminalde elle çalıştırılıyorsa yeniden sorulur; asistan
çalıştırıyorsa (soru sorulamaz) araç hangi değerin hangi kurala uymadığını yazıp durur.
"""

from __future__ import annotations

import argparse
import json
import os
import platform
import re
import secrets
import shutil
import subprocess
import sys
from datetime import date
from pathlib import Path

TASLAK = Path(__file__).resolve().parent.parent
ISKELET = TASLAK / "iskelet"
TURLER = TASLAK / "turler"
TEMALAR = TASLAK / "temalar"
TUR_ADLARI = {
    "tam": "Yayınlanacak uygulama (kurum şablonuyla uyumlu, Docker ile çalışır)",
    "yerel": "Yerel uygulama (yalnız bu bilgisayarda çalışır, yayınlanmaz; Docker yok)",
    "statik": "Statik sayfa (yalnız HTML, CSS ve JavaScript; yayınlanmaz; Docker yok)",
}
# Docker'sız türlerde iskeletten gelmeyen parçalar: sunucu, veritabanı, giriş, Docker ve kurum şablonuna geçiş
YERELDE_YOK = [
    "app/backend", "app/infra", "schema", "e2e", "specs/openapi", ".kt-scaffold", "vc_uret.py", "vc_wsl.py",
    ".dockerignore", "docs/bagimliliklar.md", "app/frontend/Dockerfile.dev", "app/frontend/.dockerignore",
    "app/frontend/nginx.release.conf", "app/frontend/nginx.security-headers.conf",
    "app/frontend/src/components/auth", "app/frontend/src/contexts/AuthContext.tsx",
    "app/frontend/src/contexts/AuthContext.test.tsx", "app/frontend/src/pages/LoginPage.tsx",
    "app/frontend/src/pages/LoginPage.test.tsx", "app/frontend/src/services", "app/frontend/src/lib/apiClient.ts",
    "app/frontend/src/lib/apiClient.test.ts", "app/frontend/src/lib/authStorage.ts",
    "app/frontend/src/lib/authStorage.test.ts", "app/frontend/src/lib/yerelHesap.ts", "app/frontend/src/types",
    "app/frontend/src/generated", ".claude/rules/vc-arka-uc.md", ".claude/skills/vc-entegrasyon",
    ".claude/skills/vc-veri",
]
# Statik türde iskeletten yalnız bunlar gelir; ortak görünümün CSS dosyaları css/ altına konur
STATIKTE_OLAN = [".claude", "docs", "specs", ".editorconfig", ".gitattributes", ".gitignore", "vc_tema.py"]
STATIKTE_YOK = [".claude/rules/vc-arka-uc.md", ".claude/rules/vc-on-yuz.md", ".claude/skills/vc-entegrasyon",
                ".claude/skills/vc-veri", "specs/openapi", "docs/bagimliliklar.md"]
ORTAK_CSS = ("olcu.css", "temel.css", "bilesen.css", "renk.css")
# Docker'sız türün vc.py'sinde olmayan komutlar: izin listesinden çıkarılır
YERELDE_OLMAYAN_KOMUT = ("sema", "sozlesme", "kayit", "veri", "bicim", "yeni", "sifirla", "yonetici", "wsl")
KATEGORILER = {
    "rapor": ("1-analiz-rapor.md", "Analiz ve rapor sitesi"),
    "dashboard": ("2-dashboard.md", "Dashboard"),
    "surec": ("3-surec-takip.md", "Süreç takip platformu"),
    "operasyon": ("4-operasyonel-yonetim.md", "Operasyonel yönetim uygulaması"),
}
SERBEST_METIN = {"VC Ornek Proje", "VC ornek proje amaci"}  # ürün adı ve amaç: kullanıcının serbest yazdığı metin
KURULUMA_AIT = {"CLAUDE.md", ".vc-taslak", ".vc-kurulum.md", ".vc-taslak.zip"}
SISTEM_DOSYALARI = {".DS_Store", "Thumbs.db", "desktop.ini"}  # Finder ve Windows Gezgini kendiliğinden yazar
ATLA = {".data", "node_modules", "__pycache__", "dist", ".venv", ".pytest_cache", ".mypy_cache", ".ruff_cache", "test-results"}

SORULAR = {
    "ad": ("Ürün adı (ekranda görünen ad, 3-60 karakter, çift tırnaksız; ör. Kredi İzleme Panosu)", r"[^\"\\`\n]{3,60}"),
    "kisa_ad": ("Kısa ad (küçük harf, rakam, kısa çizgi; 3-30 karakter; ör. kredi-izleme)", r"[a-z][a-z0-9-]{1,28}[a-z0-9]"),
    "alan": ("Ana iş alanı (küçük harf, rakam, kısa çizgi; 3-40 karakter; ör. kredi-analizi)", r"[a-z][a-z0-9-]{1,38}[a-z0-9]"),
    "on_ek": ("Ayar ön eki (büyük harf, rakam, alt çizgi; 3-20 karakter, alt çizgiyle biter; ör. KREDI_)", r"[A-Z][A-Z0-9_]{1,18}_"),
    "amac": ("Projenin amacı (tek cümle, 10-200 karakter, çift tırnaksız)", r"[^\"\\`\n]{10,200}"),
    "kategori": (
        f"Yararlanılacak kategori ({', '.join(KATEGORILER)}; birden çoksa virgülle; hiçbiri uymuyorsa serbest)",
        rf"serbest|(?:{'|'.join(KATEGORILER)})(?:,(?:{'|'.join(KATEGORILER)}))*",
    ),
    "tur": ("Proje türü (tam: yayınlanacak uygulama; yerel: yalnız bu bilgisayarda çalışan uygulama; "
            "statik: yalnız HTML sayfa)", r"tam|yerel|statik"),
    "tema": (f"Ana tema ({', '.join(sorted(d.stem for d in TEMALAR.glob('*.css')))}; "
             "önizleme: python iskelet/vc_tema.py onizle)", r"[a-z0-9-]+"),
}
KILAVUZ_DIZINI = """# Bu projenin ekran kılavuzu

{secim}

Kılavuzlar yol göstericidir, sınır değildir. Projenin kapsamı bir kılavuza uydurmak için daraltılmaz.
Kılavuzlarda karşılığı olmayan ekran ortak standartla (`docs/standart/04-tasarim.md`,
`docs/standart/05-metin-ve-dil.md`) kurulur ve yerleşim kararı aşağıya yazılır.

{liste}

## Bu projeye özgü yerleşim

Proje kurulurken görüşmeden doldurulur: hangi ekran hangi kılavuzdan yararlanır, kılavuzlarda karşılığı olmayan
ekranlar nasıl kurulur.
"""


def sor(args: argparse.Namespace) -> dict[str, str]:
    if not sys.stdin.isatty():  # asistan çalıştırıyor: soru sorulamaz, hatalı değerler tek seferde söylenir
        hatali = [f"  --{a.replace('_', '-')}: {soru}" + (f"; verilen: {v!r}" if v else "; verilmedi")
                  for a, (soru, kalip) in SORULAR.items()
                  if not ((v := getattr(args, a)) and re.fullmatch(kalip, v))]
        if hatali:
            sys.exit("Şu değerler kurala uymuyor; düzeltip yeniden çalıştırın:\n" + "\n".join(hatali))
    deger: dict[str, str] = {}
    for anahtar, (soru, kalip) in SORULAR.items():
        verilen = getattr(args, anahtar)
        while not (verilen and re.fullmatch(kalip, verilen)):
            if verilen:
                print(f"  Geçersiz değer: {verilen!r}")
            verilen = input(f"{soru}: ").strip()
        deger[anahtar] = verilen
    return deger


def _kuruluma_ait(yol: Path) -> bool:
    if yol.name in KURULUMA_AIT or yol.name in SISTEM_DOSYALARI or (yol.name.startswith(("vc-proje-taslagi", "subekisg-vc-sablonu")) and yol.suffix == ".zip"):
        return True
    # Claude, kullanıcı "bir daha sorma" deyince .claude/settings.local.json yazar
    return yol.name == ".claude" and yol.is_dir() and all(a.name == "settings.local.json" for a in yol.iterdir())


def hedefi_denetle(hedef: Path) -> None:
    """Sorular sorulmadan önce çalışır; kullanıcı yanıt verdikten sonra geri çevrilmez."""
    if TASLAK in hedef.parents or hedef == TASLAK:
        sys.exit("Yeni proje taslak klasörünün içine kurulamaz; başka bir klasör verin.")
    if hedef.exists() and not hedef.is_dir():
        sys.exit(f"Hedef bir klasör değil: {hedef}")
    dolu = [a.name for a in hedef.iterdir() if not _kuruluma_ait(a)] if hedef.exists() else []
    if dolu:
        sys.exit(f"Hedef klasör boş değil, dokunulmadı: {hedef} (içinde: {', '.join(sorted(dolu)[:5])})")


def isletim_sistemi() -> str:
    if os.name == "nt":
        return "Windows"
    if sys.platform == "darwin":
        return "macOS"
    return "Linux (WSL)" if "microsoft" in platform.release().lower() else "Linux"


def _atla(_: str, adlar: list[str]) -> list[str]:
    return [a for a in adlar if a in ATLA]


def _sil(hedef: Path, yollar: list[str]) -> None:
    for yol in yollar:
        tam = hedef / yol
        if tam.is_dir():
            shutil.rmtree(tam)
        else:
            tam.unlink(missing_ok=True)


def kopyala(hedef: Path, tur: str) -> None:
    """Projenin türüne göre parçaları koyar; türde gerekmeyen parça (ör. Docker) projeye hiç girmez."""
    if tur == "statik":
        hedef.mkdir(parents=True, exist_ok=True)
        for ad in STATIKTE_OLAN:
            kaynak = ISKELET / ad
            if kaynak.is_dir():
                shutil.copytree(kaynak, hedef / ad, dirs_exist_ok=True, ignore=_atla)
            else:
                shutil.copy2(kaynak, hedef / ad)
        _sil(hedef, STATIKTE_YOK)
        (hedef / "css").mkdir(exist_ok=True)
        for ad in ORTAK_CSS:
            shutil.copy2(ISKELET / "app" / "frontend" / "src" / "tasarim" / ad, hedef / "css" / ad)
    else:
        shutil.copytree(ISKELET, hedef, dirs_exist_ok=True, ignore=_atla)
        if tur == "yerel":
            _sil(hedef, YERELDE_YOK)
            _paket_ayari(hedef / "app" / "frontend" / "package.json")
    if tur != "tam":
        shutil.copytree(TURLER / tur, hedef, dirs_exist_ok=True, ignore=_atla)
        shutil.copy2(TURLER / "vc.py", hedef / "vc.py")
        _izinleri_daralt(hedef / ".claude" / "settings.json")


def _paket_ayari(dosya: Path) -> None:
    """Yerel türde ön yüz bilgisayardaki Node.js ile çalışır: sürüm sınırı gevşer, API tipi üretimi kalkar."""
    paket = json.loads(dosya.read_text(encoding="utf-8"))
    paket["scripts"].pop("generate-types", None)
    paket["scripts"]["dev"] = "vite --host 127.0.0.1"
    paket["engines"]["node"] = ">=22.13.0"
    dosya.write_text(json.dumps(paket, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def _izinleri_daralt(dosya: Path) -> None:
    """Docker'sız türün vc.py'sinde olmayan komutların ve dosyaların izinleri çıkarılır."""
    ayar = json.loads(dosya.read_text(encoding="utf-8"))
    izin = ayar["permissions"]
    gereksiz = re.compile(rf"vc\.py (?:{'|'.join(YERELDE_OLMAYAN_KOMUT)})\b|app/infra")
    for tur in ("allow", "ask", "deny"):
        izin[tur] = [k for k in izin.get(tur, []) if not gereksiz.search(k)]
    dosya.write_text(json.dumps(ayar, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def temayi_yaz(hedef: Path, ana: str, yanlar: list[str]) -> str:
    """Tema kataloğunu projeye koyar; ana temayı ve yan temaları projenin renk dosyasına yazar."""
    shutil.copytree(TEMALAR, hedef / "docs" / "temalar", dirs_exist_ok=True)
    sys.path.insert(0, str(ISKELET))
    sys.dont_write_bytecode = True
    from vc_tema import TemaHatasi, sec

    try:
        return sec(hedef, ana, yanlar, hedef / "docs" / "temalar")
    except TemaHatasi as hata:
        sys.exit(str(hata))


def _proje_dosyalari(hedef: Path):
    """Hedefteki dosyalar; taslağın geçici kopyası ve Git klasörü hariç."""
    for klasor, alt_klasorler, dosyalar in os.walk(hedef):
        alt_klasorler[:] = [k for k in alt_klasorler if k not in (".vc-taslak", ".git")]
        for ad in dosyalar:
            yield Path(klasor) / ad


def adlari_degistir(hedef: Path, d: dict[str, str]) -> int:
    alt_cizgili = d["kisa_ad"].replace("-", "_")
    ciftler = [
        ("VC Ornek Proje", d["ad"]), ("VC ornek proje amaci", d["amac"]), ("ornek-alan", d["alan"]),
        ("vc-ornek", d["kisa_ad"]), ("vc_ornek", alt_cizgili), ("VCORNEK_", d["on_ek"]),
    ]
    degisen = 0
    for dosya in _proje_dosyalari(hedef):
        try:
            metin = dosya.read_bytes().decode("utf-8")
        except UnicodeDecodeError:
            continue
        yeni = metin
        # Kayıtlı API sözleşmesi Türkçe harfleri İ biçiminde yazar; arka ucun ürettiğiyle birebir aynı kalmalı
        kacisli = dosya.parent.name == "openapi"
        # Proje kaydı YAML'dır: serbest metindeki ": " ya da " #" tırnaksız değeri bozar
        tirnakli = dosya.name == "answers.yml"
        for eski, yerine in ciftler:
            if kacisli:
                yerine = json.dumps(yerine)[1:-1]
            elif tirnakli and eski in SERBEST_METIN:
                yerine = json.dumps(yerine, ensure_ascii=False)
            yeni = yeni.replace(eski, yerine)
        if yeni != metin:
            dosya.write_bytes(yeni.encode("utf-8"))
            degisen += 1
    (hedef / "specs" / "ornek-alan").rename(hedef / "specs" / d["alan"])
    if d["tur"] == "tam":  # API sözleşmesi ve kurum şablonu kaydı yalnız tam türde vardır
        (hedef / "specs" / "openapi" / "vc-ornek-api.yaml").rename(hedef / "specs" / "openapi" / f"{d['kisa_ad']}-api.yaml")
        kayit = hedef / ".kt-scaffold" / "answers.yml"
        kayit.write_bytes(kayit.read_bytes().replace(b"project-" + b"0" * 32, f"project-{secrets.token_hex(16)}".encode()))
    return degisen


def kategori_adi(secim: str) -> str:
    if secim == "serbest":
        return "Serbest (kategorilere bağlı değil)"
    return " + ".join(KATEGORILER[anahtar][1] for anahtar in secim.split(","))


def kilavuzlari_koy(hedef: Path, secim: str) -> None:
    """Dört kılavuzun hepsi başvuru için kopyalanır; kategori.md bu projenin hangilerinden yararlandığını söyler."""
    kilavuz = hedef / "docs" / "kilavuz"
    kilavuz.mkdir(parents=True, exist_ok=True)
    secilen = [] if secim == "serbest" else secim.split(",")
    satirlar = []
    for anahtar, (dosya, ad) in KATEGORILER.items():
        shutil.copy2(TASLAK / "kategoriler" / dosya, kilavuz / dosya)
        durum = "bu projede kullanılır" if anahtar in secilen else "başvuru için"
        satirlar.append(f"- [{ad}]({dosya}) — {durum}")
    if secilen:
        ust = f"Yararlanılan kılavuzlar: {kategori_adi(secim)}."
    else:
        ust = "Bu proje kategorilere bağlı değil; ekranlar ortak standartla ve görüşmenin kararlarıyla kurulur."
    (kilavuz / "kategori.md").write_bytes(KILAVUZ_DIZINI.format(secim=ust, liste="\n".join(satirlar)).encode("utf-8"))


# Docker'sız türde sicilde olmayan satırlar: giriş hesabı, kurum şablonuna geçiş ve kuruma gönderme
YERELDE_SICILDE_YOK = re.compile(r"^(?:- \[ \] Yerel geliştirme hesabıyla.*|\| (?:Entegrasyon|Kurumda|GitHub deposu) \|.*)\n",
                                 re.M)


def belgeleri_koy(hedef: Path, d: dict[str, str], tema: str) -> None:
    kilavuzlari_koy(hedef, d["kategori"])
    shutil.copytree(TASLAK / "standart", hedef / "docs" / "standart", dirs_exist_ok=True)
    yer_tutucular = {
        "{{KATEGORI}}": kategori_adi(d["kategori"]),
        "{{TASLAK_SURUMU}}": (TASLAK / "SURUM").read_text(encoding="utf-8").strip(),
        "{{KURULUM_TARIHI}}": date.today().strftime("%d.%m.%Y"),
        "{{ISLETIM_SISTEMI}}": isletim_sistemi(),
        "{{PROJE_TURU}}": TUR_ADLARI[d["tur"]],
        "{{TEMA}}": tema,
    }
    for yol in (hedef / "CLAUDE.md", hedef / "docs" / "kararlar.md", hedef / "docs" / "sicil.md"):
        metin = yol.read_bytes().decode("utf-8")
        for eski, yerine in yer_tutucular.items():
            metin = metin.replace(eski, yerine)
        if d["tur"] != "tam" and yol.name == "sicil.md":
            metin = YERELDE_SICILDE_YOK.sub("", metin)
        if d["tur"] != "tam" and yol.name == "kararlar.md":  # girişsiz projede rol yoktur
            metin = re.sub(r"^\| Roller \|.*\n", "", metin, flags=re.M)
        yol.write_bytes(metin.encode("utf-8"))


def main() -> None:
    for akis in (sys.stdout, sys.stderr):
        akis.reconfigure(encoding="utf-8")  # type: ignore[union-attr]
    if sys.version_info < (3, 10):  # macOS'un hazır gelen python3'ü 3.9'dur
        sys.exit(f"Python {platform.python_version()} eski; 3.10 ya da üstü gerekir (KURULUM.md, 2. adım).")
    p = argparse.ArgumentParser(description="Taslaktan yeni proje kurar.")
    p.add_argument("--hedef", required=True, help="Yeni proje klasörü (boş olmalı)")
    for anahtar in SORULAR:
        p.add_argument(f"--{anahtar.replace('_', '-')}", dest=anahtar)
    p.add_argument("--yan-tema", default="", help="Ekranda seçilebilecek yan temalar (virgülle; isteğe bağlı)")
    p.add_argument("--git-yok", action="store_true", help="Git deposu açma")
    args = p.parse_args()
    hedef = Path(args.hedef).resolve()
    hedefi_denetle(hedef)
    d = sor(args)
    yanlar = [a.strip() for a in args.yan_tema.split(",") if a.strip()]
    bilinmeyen = [ad for ad in [d["tema"], *yanlar] if not (TEMALAR / f"{ad}.css").exists()]
    if bilinmeyen:
        sys.exit(f"Bilinmeyen tema: {', '.join(bilinmeyen)}. Temalar: "
                 f"{', '.join(sorted(t.stem for t in TEMALAR.glob('*.css')))}.")
    kopyala(hedef, d["tur"])
    degisen = adlari_degistir(hedef, d)
    tema = temayi_yaz(hedef, d["tema"], yanlar)
    belgeleri_koy(hedef, d, tema)
    # Çift tıklanan dosyalar bu bilgisayarın sistemine göre yazılır (Windows .bat, macOS .command, Linux .sh)
    subprocess.run([sys.executable, "-B", str(hedef / "vc.py"), "baslaticilar"], check=False)
    if not args.git_yok and shutil.which("git"):
        subprocess.run(["git", "init", "-q", "-b", "main", str(hedef)], check=False)
    print(f"\nProje kuruldu: {hedef}\n  Tür: {TUR_ADLARI[d['tur']]}\n  {tema}\n"
          f"  {degisen} dosyada adlar değiştirildi; kategori: {kategori_adi(d['kategori'])}")
    print("Sıradaki adımlar: KURULUM.md (görüşmeyi belgelere yaz, sicili doldur, projeyi aç"
          + (", ilk giriş)." if d["tur"] == "tam" else ")."))


if __name__ == "__main__":
    main()
