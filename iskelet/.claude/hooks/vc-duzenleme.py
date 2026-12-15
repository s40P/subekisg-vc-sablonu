#!/usr/bin/env python3
"""Ekip standardının kesin denetlenebilen kurallarını tarar; dosyayı değiştirmez.

Asistan bir dosyayı yazdıktan hemen sonra kanca olarak çalışır (.claude/settings.json). Bulgu varsa asistana
bildirir; asistan aynı anda düzeltir. `python vc.py denetle` de bütün dosyaları aynı kurallarla tarar:

    python .claude/hooks/vc-duzenleme.py --tum        projedeki bütün dosyalar
    python .claude/hooks/vc-duzenleme.py <dosya>...   verilen dosyalar

Yalnız Python'un kendi kütüphanesini kullanır ve milisaniyeler sürer. Kuralların kendisi ve gerekçesi:
docs/standart/03-teknoloji-ve-yapi.md ve docs/standart/04-tasarim.md.
"""

from __future__ import annotations

import ast
import json
import os
import re
import sys
from pathlib import Path

KOK = Path(__file__).resolve().parents[2]
EN_COK_BULGU = 12
Kural = tuple[str, str, int]  # (desen, ileti, re bayrakları)


def on_yuz_kurallari(yol: str) -> list[Kural]:
    if not yol.startswith("app/frontend/src/") or not yol.endswith((".ts", ".tsx")):
        return []
    if re.search(r"\.test\.tsx?$|\.d\.ts$|/generated/|/test/", yol):
        return []
    kurallar: list[Kural] = [
        (r"""['"`]#[0-9a-fA-F]{3,8}\b|\b(?:rgba?|hsla?)\(""",
         "Sabit renk; src/tasarim/renk.css içindeki belirteci kullanın: var(--...).", 0),
        # 1 piksellik ince çizgi serbesttir; daha büyük her ölçü belirteçten gelir
        (r"\b(?:[2-9]|[1-9]\d+)(?:\.\d+)?px\b", "Sabit piksel; src/tasarim/olcu.css belirtecini kullanın: var(--b1) … var(--b7).", 0),
        (r"(?::|\bas|<|\|)\s*any\b|\bany\[\]", "`any` kullanılmaz; tipi src/types/api.d.ts dosyasından türetin.", 0),
    ]
    if not yol.endswith("src/lib/format.ts"):
        kurallar.append((r"\.toLocale(?:Date|Time)?String\(|\.toFixed\(|Intl\.(?:NumberFormat|DateTimeFormat)\b",
                         "Sayı ve tarih yalnız src/lib/format.ts ile yazılır.", 0))
    if "/pages/" in yol or "/components/" in yol:
        kurallar.append((r"\bfetch\(", "Sayfa ve parçalar fetch çağırmaz; src/services/ altındaki hizmeti çağırın.", 0))
    return kurallar


def statik_kurallari(yol: str) -> list[Kural]:
    """Statik sayfa projesi: kökteki .html, css/ ve js/ dosyaları. Ortak görünümün dosyaları (renk, ölçü, temel,
    bileşen) ve tema dosyaları bütün projelerde aynıdır; taranmaz."""
    ortak = {"css/renk.css", "css/olcu.css", "css/temel.css", "css/bilesen.css", "js/tema.js", "js/temalar.js"}
    if not re.fullmatch(r"[^/]+\.html|css/[^/]+\.css|js/[^/]+\.js", yol) or yol in ortak:
        return []
    return [
        (r"(?<![&\w])#[0-9a-fA-F]{3,8}\b(?![^{]*\{)|\b(?:rgba?|hsla?)\(",
         "Sabit renk; css/renk.css içindeki belirteci kullanın: var(--...).", 0),
        (r"\b(?:https?:)?//(?!localhost)[\w.-]+\.[a-z]{2,}/[^\s\"']*\.(?:css|js|woff2?)\b",
         "Dışarıdan dosya yüklenmez (kurum ağında çalışmaz); dosyayı projeye koyun.", 0),
    ]


def arka_uc_kurallari(yol: str) -> list[Kural]:
    if not yol.startswith("app/backend/app/") or not yol.endswith(".py"):
        return []
    kurallar: list[Kural] = [
        (r"""\b(?:text|execute|exec_driver_sql)\(\s*f["']|\bf["']\s*(?:SELECT|INSERT|UPDATE|DELETE|WITH)\s"""
         r"""|["']\s*(?:SELECT|INSERT|UPDATE|DELETE)\s[^"']*["']\s*(?:%|\+|\.format\()""",
         "SQL metin birleştirerek kurulmaz; parametre kullanın (text(\"... :ad\") ya da SQLAlchemy ifadesi).", re.I),
    ]
    if not yol.endswith("app/core/config.py"):
        kurallar.append((r"\bos\.(?:environ|getenv)\b",
                         "Ortam değişkeni doğrudan okunmaz; ayar app/core/config.py içindeki ayar nesnesinden gelir.", 0))
    if "/app/api/" in yol:
        kurallar += [
            (r"^\s*(?:from|import)\s+app\.(?:infrastructure|domain)\b",
             "Uç kodu depoya ya da tabloya doğrudan gitmez; hizmet katmanını (app/services) çağırın.", 0),
            (r"\bselect\(|\bsession\.(?:execute|scalars?|get|add|delete)\(",
             "Uç kodu veritabanını sorgulamaz; sorgu depoda (app/infrastructure/repositories) durur.", 0),
        ]
    if "/app/domain/" in yol:
        kurallar.append((r"^\s*(?:from|import)\s+app\.(?:api|services|infrastructure|schemas)\b",
                         "domain katmanı üst katmanları içe aktarmaz.", 0))
    return kurallar


def satir_bulgulari(metin: str, kurallar: list[Kural], python: bool) -> list[tuple[int, str]]:
    derlenmis = [(re.compile(desen, bayrak), ileti) for desen, ileti, bayrak in kurallar]
    bulgular = []
    for no, satir in enumerate(metin.splitlines(), 1):
        bas = satir.lstrip()
        if bas.startswith("#" if python else ("//", "/*", "*")):
            continue
        bulgular += [(no, ileti) for desen, ileti in derlenmis if desen.search(satir)]
    return bulgular


# match_case Python 3.10'da geldi; daha eski Python'da kanca çökmeden çalışır
DALLANMA = (ast.If, ast.For, ast.AsyncFor, ast.While, ast.ExceptHandler, ast.IfExp,
            *([ast.match_case] if hasattr(ast, "match_case") else []))


def _karmasiklik(fonksiyon: ast.AST) -> int:
    """Dallanma sayısı + 1 (ruff C901'e yakın). İç içe tanımlanan fonksiyonlar ayrıca ölçülür."""
    toplam, bekleyen = 1, list(ast.iter_child_nodes(fonksiyon))
    while bekleyen:
        dugum = bekleyen.pop()
        if isinstance(dugum, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda, ast.ClassDef)):
            continue
        if isinstance(dugum, DALLANMA):
            toplam += 1
        elif isinstance(dugum, ast.comprehension):
            toplam += 1 + len(dugum.ifs)
        bekleyen.extend(ast.iter_child_nodes(dugum))
    return toplam


def fonksiyon_bulgulari(metin: str) -> list[tuple[int, str]]:
    try:
        agac = ast.parse(metin)
    except SyntaxError as hata:
        return [(hata.lineno or 1, f"Python sözdizimi hatası: {hata.msg}")]
    bulgular = []
    for dugum in ast.walk(agac):
        if not isinstance(dugum, (ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        uzunluk = (dugum.end_lineno or dugum.lineno) - dugum.lineno + 1
        if uzunluk > 50:
            bulgular.append((dugum.lineno, f"`{dugum.name}` {uzunluk} satır; fonksiyon 50 satırı geçmez, bölün."))
        if (k := _karmasiklik(dugum)) > 15:
            bulgular.append((dugum.lineno, f"`{dugum.name}` karmaşıklığı {k}; sınır 15, bölün."))
    return bulgular


def denetle(yol: Path) -> list[tuple[int, str]]:
    try:
        goreli = yol.resolve().relative_to(KOK).as_posix()
        metin = yol.read_text(encoding="utf-8", errors="replace")
    except (ValueError, OSError):
        return []
    python = goreli.endswith(".py")
    kurallar = on_yuz_kurallari(goreli) + arka_uc_kurallari(goreli) + statik_kurallari(goreli)
    if not kurallar:
        return []
    bulgular = satir_bulgulari(metin, kurallar, python)
    # app/scripts/ şablonun kendi işletim betikleridir ve şablon onları bu ölçüyle üretmez
    if python and "/app/scripts/" not in goreli:
        bulgular += fonksiyon_bulgulari(metin)
    return sorted(set(bulgular))


def tum_dosyalar() -> list[Path]:
    atla = {"node_modules", "dist", "__pycache__", ".venv"}
    kokler = (KOK / "app" / "frontend" / "src", KOK / "app" / "backend" / "app", KOK / "css", KOK / "js")
    return [p for kok in kokler for p in sorted(kok.rglob("*")) if p.is_file() and not atla & set(p.parts)] + sorted(
        KOK.glob("*.html"))


def rapor(sonuclar: dict[Path, list[tuple[int, str]]]) -> None:
    for yol, bulgular in sonuclar.items():
        print(f"{yol.resolve().relative_to(KOK).as_posix()}:", file=sys.stderr)
        for no, ileti in bulgular[:EN_COK_BULGU]:
            print(f"  {no}. satır: {ileti}", file=sys.stderr)
        if len(bulgular) > EN_COK_BULGU:
            print(f"  … {len(bulgular) - EN_COK_BULGU} bulgu daha", file=sys.stderr)


def main() -> int:
    for akis in (sys.stdout, sys.stderr):
        akis.reconfigure(encoding="utf-8")  # type: ignore[union-attr]
    if len(sys.argv) > 1:  # elle ya da vc.py denetle ile
        dosyalar = tum_dosyalar() if sys.argv[1] == "--tum" else [Path(a) for a in sys.argv[1:]]
    else:  # kanca: Claude Code düzenlenen dosyayı JSON olarak verir
        try:
            girdi = json.load(sys.stdin)
        except ValueError:
            return 0
        dosya = (girdi.get("tool_input") or {}).get("file_path")
        dosyalar = [Path(dosya)] if dosya else []
    sonuclar = {yol: b for yol in dosyalar if (b := denetle(yol))}
    if not sonuclar:
        return 0
    print("Ekip standardına uymayan yerler (düzenleme kancası):", file=sys.stderr)
    rapor(sonuclar)
    print("Düzeltin. Kural burada yanlış uyarıyorsa ürün sahibine söyleyin; kuralı atlatmayın.", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
