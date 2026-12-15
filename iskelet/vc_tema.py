#!/usr/bin/env python3
"""Renk temaları: önizleme, ana tema ve yan temalar.

    python vc.py tema                       projenin ana ve yan temalarını söyler
    python vc.py tema onizle                bütün temaları tarayıcıda yan yana, örnek bir ekran üzerinde gösterir
    python vc.py tema sec <ana> [yan,yan]   seçilen temayı ana tema yapar; verilen yan temaları seçilebilir ekler

Temalar proje klasöründeki docs/temalar/ altındadır (her tema bir .css dosyası). Ana tema renk dosyasının
:root bloğuna yazılır; yan temalar [data-tema="<ad>"] blokları olarak eklenir ve ekranda bir tema seçici
belirir. Yan tema yoksa seçici görünmez. Seçilmeyen tema projeye hiç girmez.

Proje kurulmadan önce taslağın içinden de çalışır (kurulumda temayı seçtirmek için):
    python <taslak>/iskelet/vc_tema.py onizle
Yalnız Python'un kendi kütüphanesini kullanır.
"""

from __future__ import annotations

import html
import re
import sys
import tempfile
import webbrowser
from dataclasses import dataclass
from pathlib import Path

KOK = Path(__file__).resolve().parent
# Tema seçimi ekranda tarayıcının belleğinde tutulur; anahtar her projede aynı kalır
RENK_YOLLARI = ("app/frontend/src/tasarim/renk.css", "css/renk.css")
LISTE_YOLLARI = {"app/frontend/src/tasarim/renk.css": "app/frontend/src/tasarim/temalar.ts",
                 "css/renk.css": "js/temalar.js"}
VARSAYILAN = "orman"


class TemaHatasi(Exception):
    """Kullanıcıya iz dökümü olmadan gösterilecek hata."""


@dataclass(frozen=True)
class Tema:
    ad: str
    baslik: str
    aciklama: str
    govde: str  # :root { ... } içindeki satırlar

    @property
    def koyu(self) -> bool:
        return "color-scheme: dark" in self.govde


def katalog_yeri(kok: Path = KOK) -> Path:
    """Projede docs/temalar; taslağın içinde (proje kurulmadan önce) taslağın kökündeki temalar/."""
    for aday in (kok / "docs" / "temalar", kok.parent / "temalar"):
        if aday.is_dir() and any(aday.glob("*.css")):
            return aday
    raise TemaHatasi("Tema kataloğu bulunamadı (docs/temalar).")


def katalog(yer: Path | None = None) -> dict[str, Tema]:
    """Katalogdaki temalar; varsayılan tema önce, diğerleri ada göre."""
    yer = yer or katalog_yeri()
    temalar: dict[str, Tema] = {}
    for dosya in sorted(yer.glob("*.css"), key=lambda d: (d.stem != VARSAYILAN, d.stem)):
        metin = dosya.read_text(encoding="utf-8")
        bas = re.match(r"\s*/\*\s*Tema:\s*(.+?)\n(.*?)\*/", metin, re.S)
        govde = re.search(r":root\s*\{(.*)\}", metin, re.S)
        if not bas or not govde:
            raise TemaHatasi(f"{dosya.name} tema biçiminde değil (başta '/* Tema: Ad' yorumu ve :root bloğu olmalı).")
        aciklama = " ".join(bas.group(2).split())
        temalar[dosya.stem] = Tema(dosya.stem, bas.group(1).strip(), aciklama, govde.group(1).strip("\n"))
    if not temalar:
        raise TemaHatasi(f"{yer} içinde tema yok.")
    return temalar


def renk_dosyasi(kok: Path = KOK) -> Path:
    for yol in RENK_YOLLARI:
        if (kok / yol).exists():
            return kok / yol
    raise TemaHatasi("Projenin renk dosyası bulunamadı (app/frontend/src/tasarim/renk.css ya da css/renk.css).")


# ---------- Yazma ----------

RENK_BASI = """/* Renkler. Bu dosyayı `python vc.py tema sec` yazar; temalar docs/temalar/ altındadır.
   Ana tema: {ana}.{yanlar}
   Bileşenler renk adı değil belirteç adı kullanır. Bir rengi bu projede değiştirmek gerekirse docs/temalar/
   altındaki tema dosyasında değiştirip temayı yeniden seçin; yeni tema da aynı biçimde oraya eklenir.
   Her renk zemine en az 3:1, yazı renkleri en az 4,5:1 karşıtlık taşır (docs/standart/04-tasarim.md). */
"""


def renk_css(ana: Tema, yanlar: list[Tema]) -> str:
    yan_satiri = f"\n   Yan temalar: {', '.join(t.ad for t in yanlar)} (ekrandaki tema seçiciyle açılır)." if yanlar else ""
    parcalar = [RENK_BASI.format(ana=ana.ad, yanlar=yan_satiri), f":root {{\n{ana.govde}\n}}\n"]
    for tema in yanlar:
        parcalar.append(f'\n/* Yan tema: {tema.baslik} */\n[data-tema="{tema.ad}"] {{\n{tema.govde}\n}}\n')
    return "".join(parcalar)


def liste_metni(liste_yolu: str, temalar: list[Tema]) -> str:
    ogeler = ", ".join(f"{{ad: '{t.ad}', baslik: '{t.baslik}'}}" for t in temalar)
    if liste_yolu.endswith(".ts"):
        return ("// Bu dosyayı `python vc.py tema sec` yazar. İlk tema ana temadır; diğerleri ekrandaki tema\n"
                "// seçiciyle açılan yan temalardır. Tek tema varsa seçici görünmez.\n"
                "export interface TemaBilgisi {\n  ad: string;\n  baslik: string;\n}\n\n"
                f"export const TEMALAR: TemaBilgisi[] = [{ogeler}];\n")
    return ("// Bu dosyayı `python vc.py tema sec` yazar. İlk tema ana temadır; diğerleri ekrandaki tema\n"
            "// seçiciyle açılan yan temalardır. Tek tema varsa seçici görünmez.\n"
            f"window.VC_TEMALAR = [{ogeler}];\n")


def sec(kok: Path, ana: str, yanlar: list[str], yer: Path | None = None) -> str:
    """Ana temayı ve yan temaları projenin renk dosyasına yazar; özet cümlesi döndürür."""
    temalar = katalog(yer or katalog_yeri(kok))
    bilinmeyen = [ad for ad in [ana, *yanlar] if ad not in temalar]
    if bilinmeyen:
        raise TemaHatasi(f"Bilinmeyen tema: {', '.join(bilinmeyen)}. Temalar: {', '.join(temalar)}.")
    yanlar = [ad for i, ad in enumerate(yanlar) if ad != ana and ad not in yanlar[:i]]
    renk = renk_dosyasi(kok)
    secilen = [temalar[ana], *(temalar[ad] for ad in yanlar)]
    renk.write_bytes(renk_css(secilen[0], secilen[1:]).encode("utf-8"))
    liste_yolu = LISTE_YOLLARI[renk.relative_to(kok).as_posix()]
    (kok / liste_yolu).write_bytes(liste_metni(liste_yolu, secilen).encode("utf-8"))
    ek = f"; yan temalar: {', '.join(t.baslik for t in secilen[1:])}" if yanlar else "; yan tema yok"
    return f"Ana tema: {temalar[ana].baslik}{ek}"


def durum(kok: Path = KOK) -> tuple[str, list[str]]:
    metin = renk_dosyasi(kok).read_text(encoding="utf-8")
    ana = re.search(r"Ana tema:\s*([a-z0-9-]+)", metin)
    yanlar = re.findall(r'\[data-tema="([a-z0-9-]+)"\]', metin)
    return (ana.group(1) if ana else "bilinmiyor (renk dosyası elle yazılmış)"), yanlar


# ---------- Önizleme ----------

ONIZLEME_CSS = """
*{box-sizing:border-box} body{margin:0;background:#e7e6e1;color:#1d1f1c;
font:14px/1.5 "Segoe UI Variable Text","Segoe UI",system-ui,-apple-system,"Helvetica Neue",sans-serif}
header{max-width:1500px;margin:0 auto;padding:32px 32px 8px} header h1{margin:0 0 6px;font:600 28px/1.2 Georgia,serif}
header p{margin:0 0 6px;max-width:820px;color:#45483f}
.liste{max-width:1500px;margin:0 auto;padding:16px 32px 48px;display:grid;gap:28px;
grid-template-columns:repeat(auto-fill,minmax(640px,1fr))}
.tema h2{margin:0;font:600 20px/1.3 Georgia,serif} .tema>p{margin:2px 0 10px;color:#45483f;min-height:42px}
.no{display:inline-block;min-width:28px;margin-right:6px;padding:0 8px;border-radius:14px;background:#1d1f1c;
color:#fff;font:600 14px/26px system-ui;text-align:center}
.ekran{display:grid;grid-template-columns:150px 1fr;min-height:360px;border-radius:12px;overflow:hidden;
box-shadow:0 1px 2px rgba(0,0,0,.08),0 8px 24px rgba(0,0,0,.08);background:var(--page);color:var(--ink);
color-scheme:inherit}
.kenar{background:var(--kenar-bg);color:var(--kenar-ink);padding:16px 10px;font-size:12.5px}
.kenar b{display:block;margin:0 6px 14px;font:600 14px/1.2 Georgia,serif}
.kenar span{display:block;padding:6px 8px;border-radius:999px;margin-bottom:2px}
.kenar .aktif{background:var(--kenar-aktif);color:var(--kenar-aktif-ink);font-weight:600}
.kenar small{display:block;margin:12px 8px 4px;color:var(--kenar-muted);font-size:10px;letter-spacing:.08em;
text-transform:uppercase;font-weight:600}
.icerik{padding:16px 18px}
.icerik h3{margin:0;font:600 19px/1.2 Georgia,serif} .alt{color:var(--ink-2);font-size:12.5px;margin:2px 0 12px}
.ust{display:flex;justify-content:space-between;align-items:flex-start;gap:8px}
.dugme{border:0;border-radius:999px;padding:6px 12px;font:600 12px system-ui;background:var(--accent);color:var(--accent-ink)}
.dugme.ikinci{background:var(--surface);color:var(--ink);border:1px solid var(--border-strong)}
.kpiler{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-bottom:10px}
.kart{background:var(--surface);border:1px solid var(--border);border-radius:10px;padding:10px 12px}
.kpi small{color:var(--ink-2);font-size:11px} .kpi div{font:600 20px/1.3 Georgia,serif}
.iyi{color:var(--good-text);font-weight:600} .kotu{color:var(--bad-text);font-weight:600} .soluk{color:var(--muted)}
.ikili{display:grid;grid-template-columns:1fr 1.3fr;gap:8px}
.cubuk{font-size:11.5px;margin-bottom:6px} .cubuk i{display:block;height:6px;border-radius:3px;background:var(--surface-2);margin-top:2px}
.cubuk i b{display:block;height:100%;border-radius:3px;background:var(--s1)}
table{width:100%;border-collapse:collapse;font-size:11.5px} th{text-align:left;color:var(--ink-2);font-weight:600}
th,td{padding:4px 2px;border-bottom:1px solid var(--grid)}
.rozet{display:inline-block;padding:0 7px;border-radius:999px;font-size:10.5px;font-weight:600;line-height:18px}
.r-iyi{background:var(--st-good-soft);color:var(--good-text)} .r-uyari{background:var(--st-warning-soft);color:var(--st-warning-text)}
.r-kritik{background:var(--st-critical-soft);color:var(--bad-text)}
.seriler{display:flex;gap:4px;margin-top:10px;align-items:flex-end;height:44px}
.seriler i{flex:1;border-radius:3px 3px 0 0}
@media (max-width:700px){.liste{grid-template-columns:1fr;padding:12px}.ekran{grid-template-columns:1fr}.kenar{display:none}}
"""

ORNEK_EKRAN = """<div class="ekran"><nav class="kenar"><b>{urun}</b><span class="aktif">Genel bakış</span>
<small>İnceleme</small><span>Bölgeler</span><span>Şubeler</span><small>Yönetim</small><span>Kullanıcılar</span></nav>
<div class="icerik"><div class="ust"><div><h3>Genel bakış</h3><p class="alt">Kasım ayında gelen başvurular</p></div>
<div><button class="dugme ikinci">İndir</button> <button class="dugme">Yeni kayıt</button></div></div>
<div class="kpiler"><div class="kart kpi"><small>Gelen başvuru</small><div>12.480</div><small><span class="iyi">+%8,2</span> geçen aya göre</small></div>
<div class="kart kpi"><small>Ortalama süre</small><div>2,4 gün</div><small><span class="iyi">−%12,0</span> geçen aya göre</small></div>
<div class="kart kpi"><small>Bekleyen</small><div>318</div><small><span class="kotu">+%6,5</span> geçen aya göre</small></div></div>
<div class="ikili"><div class="kart"><div class="cubuk">Marmara <i><b style="width:92%"></b></i></div>
<div class="cubuk">Ege <i><b style="width:58%"></b></i></div><div class="cubuk">İç Anadolu <i><b style="width:52%"></b></i></div>
<div class="seriler"><i style="height:60%;background:var(--s1)"></i><i style="height:85%;background:var(--s2)"></i>
<i style="height:45%;background:var(--s3)"></i><i style="height:70%;background:var(--s4)"></i><i style="height:35%;background:var(--s5)"></i>
<i style="height:55%;background:var(--s6)"></i></div></div>
<div class="kart"><table><tr><th>Şube</th><th>Başvuru</th><th>Durum</th></tr>
<tr><td>Çınarlı</td><td>1.284</td><td><span class="rozet r-iyi">Zamanında</span></td></tr>
<tr><td>Kordon</td><td>987</td><td><span class="rozet r-uyari">Gecikmede</span></td></tr>
<tr><td>Meydan</td><td>941</td><td><span class="rozet r-kritik">Kritik</span></td></tr>
<tr><td class="soluk">Sahil</td><td class="soluk">902</td><td class="soluk">Kapandı</td></tr></table></div></div></div></div>"""


def onizleme_html(temalar: dict[str, Tema], urun: str = "Örnek Proje", secili: tuple[str, list[str]] | None = None) -> str:
    bloklar = "\n".join(f'[data-tema="{t.ad}"] {{\n{t.govde}\n}}' for t in temalar.values())
    kartlar = []
    for sira, tema in enumerate(temalar.values(), 1):
        etiket = ""
        if secili and tema.ad == secili[0]:
            etiket = " · şu an ana tema"
        elif secili and tema.ad in secili[1]:
            etiket = " · şu an yan tema"
        tur = "koyu" if tema.koyu else "açık"
        kartlar.append(f'<section class="tema"><h2><span class="no">{sira}</span>{html.escape(tema.baslik)}'
                       f'<span class="soluk" style="font:400 13px system-ui"> ({tur}{etiket})</span></h2>'
                       f"<p>{html.escape(tema.aciklama)}</p><div data-tema=\"{tema.ad}\">"
                       f"{ORNEK_EKRAN.format(urun=html.escape(urun))}</div></section>")
    return (f'<!doctype html><html lang="tr"><head><meta charset="utf-8"><meta name="viewport" '
            f'content="width=device-width, initial-scale=1"><title>Tema seçimi</title><style>{ONIZLEME_CSS}\n{bloklar}'
            f"</style></head><body><header><h1>Projeniz için bir tema seçin</h1>"
            f"<p>Aşağıda aynı örnek ekran her temada gösteriliyor. Beğendiğiniz temanın <b>adını ya da numarasını</b> "
            f"Claude'a yazın; o tema projenin ana teması olur.</p><p>Birden çok tema beğendiyseniz biri ana tema olur, "
            f"diğerlerini <b>yan tema</b> olarak ekleyebilirsiniz: ekranda küçük bir tema seçici belirir ve kullanıcı "
            f"temalar arasında geçebilir. Yalnız seçtiğiniz temalar projeye girer.</p></header>"
            f'<main class="liste">{"".join(kartlar)}</main></body></html>')


def onizle(kok: Path = KOK, ac: bool = True) -> Path:
    temalar = katalog(katalog_yeri(kok))
    try:
        secili: tuple[str, list[str]] | None = durum(kok)
    except TemaHatasi:
        secili = None  # taslağın içinden, proje kurulmadan önce
    hedef = Path(tempfile.gettempdir()) / "vc-tema-onizleme.html"
    hedef.write_bytes(onizleme_html(temalar, secili=secili).encode("utf-8"))
    if ac:
        webbrowser.open(hedef.as_uri())
    return hedef


def main(arguman: list[str], kok: Path = KOK) -> int:
    islem = arguman[0] if arguman else "durum"
    try:
        if islem == "durum":
            ana, yanlar = durum(kok)
            print(f"Ana tema: {ana}" + (f"; yan temalar: {', '.join(yanlar)}" if yanlar else "; yan tema yok"))
            print(f"Katalogdaki temalar: {', '.join(katalog(katalog_yeri(kok)))}. Önizleme: python vc.py tema onizle")
        elif islem == "onizle":
            yol = onizle(kok, ac="--acma" not in arguman)
            print(f"✓ Temaların önizlemesi tarayıcıda açıldı: {yol}")
        elif islem == "sec" and len(arguman) in (2, 3):
            yanlar = [a.strip() for a in arguman[2].split(",") if a.strip()] if len(arguman) == 3 else []
            print(f"✓ {sec(kok, arguman[1], yanlar)}")
        else:
            print(__doc__)
            return 2
    except TemaHatasi as hata:
        print(f"✗ {hata}")
        return 1
    return 0


if __name__ == "__main__":
    for akis in (sys.stdout, sys.stderr):
        akis.reconfigure(encoding="utf-8")  # type: ignore[union-attr]
    sys.exit(main(sys.argv[1:]))
