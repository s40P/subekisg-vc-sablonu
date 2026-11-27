#!/usr/bin/env python3
"""Kod üretici: kabul edilmiş gereksinim belgesinden ekip kurallarına uygun başlangıç kodu yazar.

    python vc.py yeni alan  <PRD yolu> [--kiracisiz] [--izin kaynak:eylem]
    python vc.py yeni sayfa <PRD yolu> <sayfa-adi> <rota, ör. notlar> [--baslik "Ekrandaki başlık"] [--izin kaynak:eylem]

`alan` arka ucu üretir: tablo modeli, depo, hizmet, şema, korumalı liste ucu, testler ve kayıt dosyalarına
bağlantı. Kod, kurum şablonunun (kt-scaffold) kendi üreticisinin yazdığıyla birebir aynıdır; aşağıdaki
"ŞABLONDAN ALINAN" bölümü şablonun `src/kt_scaffold/operations.py` dosyasından değiştirilmeden alınmıştır.
Şablon ilerlediğinde bu bölüm yenilenir (taslağın CLAUDE.md dosyasında yazılı).

`sayfa` ön yüzü üretir: şablonun dosya düzeni, rota kaydı, yetki denetimi ve testleri korunur; sayfa ekip
tasarım setiyle (Kabuk içinde SayfaBasligi, Kart, Tablo, durum parçaları) kurulur ve kayıt tipi API
sözleşmesinden (src/types/api.d.ts) türetilir.

Üretici var olan bir dosyanın üzerine yazmaz; çakışma varsa hiçbir şey yazmadan durur. Yalnız Python'un kendi
kütüphanesini kullanır.
"""

from __future__ import annotations

import argparse
import json
import keyword
import re
import sys
from pathlib import Path

KOK = Path(__file__).resolve().parent


class UretimHatasi(Exception):
    """Kullanıcıya iz dökümü olmadan gösterilecek hata."""


def safe_join(root: Path, relative: str | Path) -> Path:
    """Şablon kodunun beklediği yardımcı: proje köküne göre yol."""
    return root / relative


# ======================= ŞABLONDAN ALINAN (kt-scaffold operations.py) — elle değiştirmeyin =======================

def _slug(value: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    if not slug or not re.fullmatch(r"[a-z][a-z0-9]*(?:-[a-z0-9]+)*", slug):
        raise ValueError("değer güvenli kısa ad biçimine dönüştürülemiyor")
    return slug


def _insert_before_marker(text: str, marker: str, line: str) -> str:
    if marker not in text:
        raise ValueError(f"üretilmiş kayıt belirteci eksik: {marker}")
    if line in text:
        return text
    return text.replace(marker, f"{line}\n{marker}")


def _insert_sorted_python_import(text: str, marker: str, line: str) -> str:
    if marker not in text:
        raise ValueError(f"üretilmiş kayıt belirteci eksik: {marker}")
    if line in text:
        return text
    lines = text.splitlines()
    marker_index = lines.index(marker)
    while marker_index > 0 and not lines[marker_index - 1]:
        del lines[marker_index - 1]
        marker_index -= 1
    start = marker_index
    while start > 0:
        previous = lines[start - 1]
        if previous.startswith("from app."):
            start -= 1
            continue
        if previous.strip() == ")":
            block_start = start - 2
            while block_start >= 0 and not lines[block_start].startswith("from app."):
                block_start -= 1
            if block_start >= 0 and " import (" in lines[block_start]:
                start = block_start
                continue
        break

    blocks: list[str] = []
    cursor = start
    while cursor < marker_index:
        block = [lines[cursor]]
        if " import (" in lines[cursor]:
            cursor += 1
            while cursor < marker_index:
                block.append(lines[cursor])
                if lines[cursor].strip() == ")":
                    break
                cursor += 1
        blocks.append("\n".join(block))
        cursor += 1
    imports = sorted({*blocks, line})
    flattened = [item for block in imports for item in block.splitlines()]
    lines[start:marker_index] = [*flattened, ""]
    return "\n".join(lines) + "\n"


def _python_import(module: str, imported: str, *, noqa: str | None = None) -> str:
    suffix = f"  # noqa: {noqa}" if noqa else ""
    single = f"from {module} import {imported}{suffix}"
    if len(single) <= 100:
        return single
    return f"from {module} import ({suffix}\n    {imported},\n)"


def _permission_code(value: str) -> str:
    if not re.fullmatch(r"[a-z][a-z0-9_.-]*:[a-z][a-z0-9_.-]*", value):
        raise ValueError("`permission`, küçük harfli `resource:action` biçimini kullanmalıdır")
    return value


def _python_domain_files(
    root: Path,
    spec: Path,
    capability: str,
    tenant_scoped: bool,
    permission: str,
) -> tuple[dict[str, bytes], set[str]]:
    snake = capability.replace("-", "_")
    class_name = "".join(part.title() for part in capability.split("-"))
    model_path = f"app/backend/app/domain/models/{snake}.py"
    sqlalchemy_names = (
        "BigInteger, ForeignKey, Identity, Index, Text, text"
        if tenant_scoped
        else "BigInteger, Identity, Index, Text, text"
    )
    tenant_import = f"from sqlalchemy import {sqlalchemy_names}"
    tenant_column = (
        "    tenant_id: Mapped[int] = mapped_column(\n"
        "        BigInteger,\n"
        '        ForeignKey("tenant.tenant_id", ondelete="RESTRICT"),\n'
        "        nullable=False,\n"
        "        index=True,\n"
        "    )\n"
        if tenant_scoped
        else ""
    )
    domain_model_import = _python_import(f"app.domain.models.{snake}", class_name)
    repository_class_import = _python_import(
        f"app.infrastructure.repositories.{snake}_repository",
        f"{class_name}Repository",
    )
    response_import = _python_import(
        f"app.schemas.{snake}",
        f"{class_name}Response",
    )
    service_class_import = _python_import(
        f"app.services.{snake}_service",
        f"{class_name}Service",
    )
    model = (
        f'"""Persistence authority generated from {spec.as_posix()}."""\n\n'
        f"{tenant_import}\n"
        "from sqlalchemy.orm import Mapped, mapped_column\n\n"
        "from app.db.base_class import Base\n"
        "from app.domain.models.mixins import AuditSoftDeleteMixin, new_public_id\n\n\n"
        f"class {class_name}(\n"
        "    AuditSoftDeleteMixin,\n"
        "    Base,\n"
        "):\n"
        f'    __tablename__ = "{snake}"\n'
        "    __table_args__ = (\n"
        "        Index(\n"
        f'            "ix_{snake}_active_public_id",\n'
        '            "public_id",\n'
        '            postgresql_where=text("is_deleted = false"),\n'
        "        ),\n"
        "        {\n"
        '            "comment": (\n'
        '                "Domain skeleton traced to "\n'
        f'                "{spec.as_posix()}."\n'
        "            ),\n"
        "        },\n"
        "    )\n\n"
        f"    {snake}_id: Mapped[int] = mapped_column(\n"
        "        BigInteger,\n"
        "        Identity(),\n"
        "        primary_key=True,\n"
        "    )\n"
        "    public_id: Mapped[str] = mapped_column(\n"
        "        Text,\n"
        "        default=new_public_id,\n"
        "        nullable=False,\n"
        "        unique=True,\n"
        "    )\n"
        f"{tenant_column}"
    )
    repository = (
        f'"""Tenant-safe queries for {class_name}."""\n\n'
        "from collections.abc import Sequence\n\n"
        "from sqlalchemy import select\n"
        "from sqlalchemy.ext.asyncio import AsyncSession\n\n"
        f"{domain_model_import}\n"
        + ("from app.domain.models.tenant import Tenant\n" if tenant_scoped else "")
        + "\n\n"
        f"class {class_name}Repository:\n"
        "    async def list_active(\n"
        "        self,\n"
        "        session: AsyncSession,\n"
        "        tenant_public_id: str | None,\n"
        f"    ) -> Sequence[{class_name}]:\n"
        f"        statement = select({class_name}).where(\n"
        f"            {class_name}.is_deleted.is_(False),\n"
        "        )\n"
        + (
            "        if tenant_public_id is None:\n"
            "            return []\n"
            "        statement = statement.join(\n"
            "            Tenant,\n"
            f"            {class_name}.tenant_id == Tenant.tenant_id,\n"
            "        )\n"
            "        statement = statement.where(\n"
            "            Tenant.public_id == tenant_public_id,\n"
            "            Tenant.is_deleted.is_(False),\n"
            "            Tenant.is_active.is_(True),\n"
            "        )\n"
            if tenant_scoped
            else ""
        )
        + "        statement = statement.order_by(\n"
        f"            {class_name}.created_at.desc(),\n"
        f"            {class_name}.{snake}_id.desc(),\n"
        "        ).limit(100)\n"
        "        return (await session.scalars(statement)).all()\n"
    )
    repository_assignment = f"        self.repository = repository or {class_name}Repository()"
    if len(repository_assignment) > 100:
        repository_assignment = (
            "        self.repository = (\n"
            f"            repository or {class_name}Repository()\n"
            "        )"
        )
    service = (
        f'"""Application boundary traced to {spec.as_posix()}."""\n\n'
        "from collections.abc import Sequence\n\n"
        "from sqlalchemy.ext.asyncio import AsyncSession\n\n"
        f"{domain_model_import}\n"
        f"{repository_class_import}\n\n"
        f'REQUIRED_PERMISSION = "{permission}"\n'
        f"TENANT_SCOPED = {tenant_scoped!r}\n\n\n"
        f"class {class_name}Service:\n"
        "    def __init__(\n"
        "        self,\n"
        f"        repository: {class_name}Repository | None = None,\n"
        "    ) -> None:\n"
        f"{repository_assignment}\n\n"
        "    async def list_active(\n"
        "        self,\n"
        "        session: AsyncSession,\n"
        "        tenant_public_id: str | None,\n"
        f"    ) -> Sequence[{class_name}]:\n"
        "        return await self.repository.list_active(session, tenant_public_id)\n"
    )
    schemas = (
        f'"""Public response contract traced to {spec.as_posix()}."""\n\n'
        "from datetime import datetime\n\n"
        "from pydantic import BaseModel, ConfigDict\n\n\n"
        f"class {class_name}Response(BaseModel):\n"
        "    model_config = ConfigDict(from_attributes=True)\n\n"
        "    public_id: str\n"
        "    created_at: datetime\n"
        "    updated_at: datetime\n"
    )
    router_assignment = f'router = APIRouter(prefix="/{capability}", tags=["{capability}"])'
    if len(router_assignment) > 100:
        router_assignment = (
            f'router = APIRouter(\n    prefix="/{capability}",\n    tags=["{capability}"],\n)'
        )
    response_return = (
        f"    return [{class_name}Response.model_validate(record) for record in records]"
    )
    if len(response_return) > 100:
        response_expression = (
            f"        {class_name}Response.model_validate(record) for record in records"
        )
        if len(response_expression) <= 100:
            response_return = f"    return [\n{response_expression}\n    ]"
        else:
            response_return = (
                "    return [\n"
                f"        {class_name}Response.model_validate(record)\n"
                "        for record in records\n"
                "    ]"
            )
    dependencies = f'    dependencies=[Depends(require_permission("{permission}"))],'
    if len(dependencies) > 100:
        dependencies = (
            "    dependencies=[\n"
            "        Depends(\n"
            f'            require_permission("{permission}")\n'
            "        )\n"
            "    ],"
        )
    router = (
        f'"""Protected walking-skeleton endpoint for {spec.as_posix()}."""\n\n'
        "from typing import Annotated\n\n"
        "from fastapi import APIRouter, Depends\n"
        "from sqlalchemy.ext.asyncio import AsyncSession\n\n"
        "from app.api.auth.dependencies import CurrentContext, require_permission\n"
        "from app.db.session import get_db\n"
        f"{response_import}\n"
        f"{service_class_import}\n\n"
        f"{router_assignment}\n"
        f"service = {class_name}Service()\n\n\n"
        "@router.get(\n"
        '    "",\n'
        f"    response_model=list[{class_name}Response],\n"
        f"{dependencies}\n"
        ")\n"
        f"async def list_{snake}(\n"
        "    session: Annotated[AsyncSession, Depends(get_db)],\n"
        "    context: CurrentContext,\n"
        f") -> list[{class_name}Response]:\n"
        "    tenant_id = str(context.tenant_id) if context.tenant_id else None\n"
        "    records = await service.list_active(session, tenant_id)\n"
        f"{response_return}\n"
    )
    repository_behavior_test = (
        "@pytest.mark.asyncio\n"
        "async def test_repository_enforces_tenant_and_soft_delete_filters() -> None:\n"
        "    scalar_result = Mock()\n"
        "    scalar_result.all.return_value = []\n"
        "    session = AsyncMock(spec=AsyncSession)\n"
        "    session.scalars.return_value = scalar_result\n"
        f"    repository = {class_name}Repository()\n\n"
        "    assert await repository.list_active(session, None) == []\n"
        "    session.scalars.assert_not_awaited()\n\n"
        '    assert await repository.list_active(session, "tenant-public-id") == []\n'
        "    statement = session.scalars.await_args.args[0]\n"
        "    sql = str(statement)\n"
        f'    assert "{snake}.is_deleted IS false" in sql\n'
        '    assert "JOIN tenant" in sql\n'
        '    assert "tenant.public_id" in sql\n'
        '    assert "tenant.is_deleted IS false" in sql\n'
        '    assert "tenant.is_active IS true" in sql\n'
        '    assert "tenant-public-id" in statement.compile().params.values()\n\n\n'
        if tenant_scoped
        else (
            "@pytest.mark.asyncio\n"
            "async def test_repository_enforces_soft_delete_filter() -> None:\n"
            "    scalar_result = Mock()\n"
            "    scalar_result.all.return_value = []\n"
            "    session = AsyncMock(spec=AsyncSession)\n"
            "    session.scalars.return_value = scalar_result\n"
            f"    repository = {class_name}Repository()\n\n"
            "    assert await repository.list_active(session, None) == []\n"
            "    statement = session.scalars.await_args.args[0]\n"
            "    sql = str(statement)\n"
            f'    assert "{snake}.is_deleted IS false" in sql\n'
            '    assert "JOIN tenant" not in sql\n\n\n'
        )
    )
    test = (
        f'"""Generated contract tests for {spec.as_posix()}."""\n\n'
        "from unittest.mock import AsyncMock, Mock\n\n"
        "import pytest\n"
        "from sqlalchemy.ext.asyncio import AsyncSession\n\n"
        f"{domain_model_import}\n"
        f"{repository_class_import}\n"
        f"from app.services.{snake}_service import (\n"
        "    REQUIRED_PERMISSION,\n"
        "    TENANT_SCOPED,\n"
        f"    {class_name}Service,\n"
        ")\n\n"
        "pytestmark = pytest.mark.unit\n\n\n"
        "def test_generated_vertical_declares_lifecycle_and_authorization_contract() -> None:\n"
        f"    columns = set({class_name}.__table__.columns.keys())\n"
        "    mandatory = {\n"
        '        "public_id",\n'
        '        "props",\n'
        '        "created_at",\n'
        '        "updated_at",\n'
        '        "created_by",\n'
        '        "updated_by",\n'
        '        "is_deleted",\n'
        '        "deleted_at",\n'
        '        "deleted_by",\n'
        "    }\n"
        "    assert mandatory <= columns\n"
        f"    assert TENANT_SCOPED is {tenant_scoped!r}\n"
        f'    assert REQUIRED_PERMISSION == "{permission}"\n'
        "\n\n"
        f"{repository_behavior_test}"
        "@pytest.mark.asyncio\n"
        "async def test_service_returns_repository_records_for_active_tenant() -> None:\n"
        f'    record = {class_name}(public_id="record-public-id")\n'
        f"    repository = {class_name}Repository()\n"
        "    repository.list_active = AsyncMock(return_value=[record])\n"
        "    session = AsyncMock(spec=AsyncSession)\n"
        f"    service = {class_name}Service(repository)\n\n"
        '    records = await service.list_active(session, "tenant-public-id")\n\n'
        "    assert list(records) == [record]\n"
        '    repository.list_active.assert_awaited_once_with(session, "tenant-public-id")\n'
    )

    models_init_path = "app/backend/app/domain/models/__init__.py"
    models_init = safe_join(root, models_init_path).read_text(encoding="utf-8")
    models_init = _insert_sorted_python_import(
        models_init,
        "# kt-scaffold:model-imports",
        _python_import(f"app.domain.models.{snake}", class_name),
    )
    models_init = _insert_before_marker(
        models_init,
        "    # kt-scaffold:model-exports",
        f'    "{class_name}",',
    )
    base_path = "app/backend/app/db/base.py"
    base = safe_join(root, base_path).read_text(encoding="utf-8")
    base = _insert_sorted_python_import(
        base,
        "# kt-scaffold:model-registry",
        _python_import(
            f"app.domain.models.{snake}",
            class_name,
            noqa="E402,F401",
        ),
    )
    api_registry_path = "app/backend/app/api/router.py"
    api_registry = safe_join(root, api_registry_path).read_text(encoding="utf-8")
    api_registry = _insert_sorted_python_import(
        api_registry,
        "# kt-scaffold:router-imports",
        _python_import(
            f"app.api.{snake}.router",
            f"router as {snake}_router",
        ),
    )
    api_registry = _insert_before_marker(
        api_registry,
        "# kt-scaffold:router-registration",
        f"router.include_router({snake}_router)",
    )
    files = {
        model_path: model.encode(),
        f"app/backend/app/infrastructure/repositories/{snake}_repository.py": repository.encode(),
        f"app/backend/app/services/{snake}_service.py": service.encode(),
        f"app/backend/app/schemas/{snake}.py": schemas.encode(),
        f"app/backend/app/api/{snake}/__init__.py": b'"""Generated domain API package."""\n',
        f"app/backend/app/api/{snake}/router.py": router.encode(),
        f"app/backend/tests/domain/test_{snake}.py": test.encode(),
        models_init_path: models_init.encode(),
        base_path: base.encode(),
        api_registry_path: api_registry.encode(),
    }
    return files, {models_init_path, base_path, api_registry_path}

# ======================= ŞABLONDAN ALINAN BÖLÜMÜN SONU =======================


def kabul_edilmis_belge(yol: str) -> tuple[Path, str]:
    """Gereksinim belgesinin yolunu ve yetenek adını döndürür; belge onaylı değilse durur."""
    goreli = Path(yol.replace("\\", "/"))
    if goreli.is_absolute():
        goreli = goreli.resolve().relative_to(KOK)
    if goreli.name != "PRD.md" or not goreli.parts or goreli.parts[0] != "specs":
        raise UretimHatasi("Belge yolu specs/<alan>/PRDs/<nnn>-<ad>/PRD.md biçiminde olmalı.")
    dosya = KOK / goreli
    if not dosya.is_file():
        raise UretimHatasi(f"Gereksinim belgesi yok: {goreli.as_posix()}")
    if not re.search(r"^Status:\s*Accepted\s*$", dosya.read_text(encoding="utf-8"), re.M | re.I):
        raise UretimHatasi("Kod yalnız onaylı belgeden üretilir: belgede 'Status: Accepted' yok. Önce ürün sahibine onaylatın.")
    ad = _slug(goreli.parent.name.split("-", 1)[-1])
    if any(keyword.iskeyword(parca) for parca in ad.split("_")):
        raise UretimHatasi(f"'{ad}' adı Python'da ayrılmış bir sözcük içeriyor; belgenin klasör adını değiştirin "
                           "(ör. 001-not yerine 001-notlar).")
    return goreli, ad


def yaz(dosyalar: dict[str, bytes], guncellenebilir: set[str]) -> list[str]:
    """Önce bütün çakışmaları denetler, sonra yazar. Değişen dosyaların listesini döndürür."""
    cakisan = [
        yol
        for yol, icerik in dosyalar.items()
        if yol not in guncellenebilir and (KOK / yol).exists() and (KOK / yol).read_bytes() != icerik
    ]
    if cakisan:
        raise UretimHatasi("Bu dosyalar zaten var ve farklı; hiçbir şey yazılmadı:\n  " + "\n  ".join(cakisan))
    degisen = []
    for yol, icerik in dosyalar.items():
        hedef = KOK / yol
        if hedef.exists() and hedef.read_bytes() == icerik:
            continue
        hedef.parent.mkdir(parents=True, exist_ok=True)
        hedef.write_bytes(icerik)
        degisen.append(yol)
    return degisen


def alan(belge: str, kiracili: bool, izin: str | None) -> None:
    spec, yetenek = kabul_edilmis_belge(belge)
    yilan = yetenek.replace("-", "_")
    izin = _permission_code(izin or f"{yilan}:read")
    dosyalar, kayitlar = _python_domain_files(KOK, spec, yetenek, kiracili, izin)
    degisen = yaz(dosyalar, kayitlar)
    sinif = "".join(parca.title() for parca in yetenek.split("-"))
    print("\n".join(f"✓ {yol}" for yol in degisen) or "Değişen dosya yok; alan zaten üretilmiş.")
    print(
        f"""
Sıradaki adımlar:
  1. Modeli (app/backend/app/domain/models/{yilan}.py) gereksinim belgesindeki alanlarla tamamla.
  2. python vc.py sema uret {yilan}  → üretilen geçişi oku → python vc.py sema uygula
  3. Liste ucu en çok 100 kayıt döndürür; standart sayfalama ister (docs/standart/03): sayfa ve boyut ekle.
  4. '{izin}' izni şimdilik yalnız süper yöneticide açık. Rollere bağlamak için geçişe kayıt ekle
     (örnek: schema/alembic/versions/*_platform_baseline.py içindeki app_permission ekleme).
  5. Yeni davranışın testlerini tests/ altına ekle; sonra python vc.py sozlesme.
  6. Ekran gerekiyorsa: python vc.py yeni sayfa {spec.as_posix()} <sayfa-adi> <rota>
     (sayfa, sözleşmedeki {sinif}Response tipini kullanır)."""
    )


def _sayfa_kaynagi(spec: str, bilesen: str, hizmet: str, kayit: str, kisa: str) -> str:
    anahtar = f"pages.{kisa}"
    return f"""// {spec} belgesinden üretildi. Sütunları ve metinleri gereksinim belgesine göre tamamlayın.
import {{useEffect, useState}} from 'react';
import {{BosDurum, HataDurumu, Kart, SayfaBasligi, Tablo, Yukleniyor, type Sutun}} from '@/components/ui';
import {{useIntl}} from '@/contexts/IntlContext';
import {{tarihSaat}} from '@/lib/format';
import {{{hizmet}, type {kayit}}} from '@/services/{kisa}';

type Durum = {{tur: 'yukleniyor'}} | {{tur: 'hazir'; kayitlar: {kayit}[]}} | {{tur: 'hata'}};

export default function {bilesen}() {{
  const {{t}} = useIntl();
  const [durum, setDurum] = useState<Durum>({{tur: 'yukleniyor'}});
  const [deneme, setDeneme] = useState(0);

  useEffect(() => {{
    let etkin = true;
    void {hizmet}.listActive()
      .then((kayitlar) => {{
        if (etkin) setDurum({{tur: 'hazir', kayitlar}});
      }})
      .catch(() => {{
        if (etkin) setDurum({{tur: 'hata'}});
      }});
    return () => {{
      etkin = false;
    }};
  }}, [deneme]);

  function yenidenDene() {{
    setDurum({{tur: 'yukleniyor'}});
    setDeneme((sayi) => sayi + 1);
  }}

  const sutunlar: Sutun<{kayit}>[] = [
    {{
      anahtar: 'olusturma',
      baslik: t('{anahtar}.columns.created'),
      hucre: (k) => tarihSaat(k.created_at),
      sirala: (k) => k.created_at,
    }},
    {{
      anahtar: 'guncelleme',
      baslik: t('{anahtar}.columns.updated'),
      hucre: (k) => tarihSaat(k.updated_at),
      sirala: (k) => k.updated_at,
    }},
  ];

  return (
    <>
      <SayfaBasligi baslik={{t('{anahtar}.title')}} />
      <Kart baslik={{t('{anahtar}.listTitle')}}>
        {{durum.tur === 'yukleniyor' && <Yukleniyor />}}
        {{durum.tur === 'hata' && <HataDurumu yenidenDene={{yenidenDene}} />}}
        {{durum.tur === 'hazir' && durum.kayitlar.length === 0 && <BosDurum baslik={{t('{anahtar}.empty')}} />}}
        {{durum.tur === 'hazir' && durum.kayitlar.length > 0 && (
          <Tablo
            etiket={{t('{anahtar}.listTitle')}}
            sutunlar={{sutunlar}}
            satirlar={{durum.kayitlar}}
            satirAnahtari={{(k) => k.public_id}}
          />
        )}}
      </Kart>
    </>
  );
}}
"""


def _sayfa_testi(bilesen: str, hizmet: str, kisa: str, bos: str) -> str:
    return f"""import {{render, screen}} from '@testing-library/react';
import {{afterEach, describe, expect, it, vi}} from 'vitest';
import {{IntlProvider}} from '@/contexts/IntlContext';
import {bilesen} from '@/pages/{bilesen}';
import {{{hizmet}}} from '@/services/{kisa}';

const kayit = {{
  public_id: 'kayit-1',
  created_at: '2026-01-02T03:04:05.000Z',
  updated_at: '2026-01-03T03:04:05.000Z',
}};

function ciz() {{
  render(
    <IntlProvider>
      <{bilesen} />
    </IntlProvider>,
  );
}}

describe('{bilesen}', () => {{
  afterEach(() => vi.restoreAllMocks());

  it('kayıtları tabloda gösterir', async () => {{
    const listActive = vi.spyOn({hizmet}, 'listActive').mockResolvedValue([kayit]);
    ciz();
    expect(await screen.findByRole('table')).toBeInTheDocument();
    expect(listActive).toHaveBeenCalledOnce();
  }});

  it('kayıt yoksa boş durumu gösterir', async () => {{
    vi.spyOn({hizmet}, 'listActive').mockResolvedValue([]);
    ciz();
    expect(await screen.findByText('{bos}')).toBeInTheDocument();
  }});

  it('yüklenemezse sade hata durumunu gösterir, teknik metni göstermez', async () => {{
    vi.spyOn({hizmet}, 'listActive').mockRejectedValue(new Error('offline'));
    ciz();
    expect(await screen.findByRole('alert')).toBeInTheDocument();
    expect(screen.queryByText(/offline/)).not.toBeInTheDocument();
  }});
}});
"""


def _hizmet_kaynagi(spec: str, hizmet: str, kayit: str, sabit: str, uc: str, sinif: str) -> str:
    return f"""/** {spec} belgesinden üretilen API hizmeti. Kayıt tipi API sözleşmesinden gelir; elle yazılmaz. */
import {{apiRequest}} from '@/lib/apiClient';
import type {{components}} from '@/types/api';

export type {kayit} = components['schemas']['{sinif}Response'];

export const {sabit}_ENDPOINT = '{uc}';

export const {hizmet} = {{
  listActive(): Promise<{kayit}[]> {{
    return apiRequest<{kayit}[]>({sabit}_ENDPOINT);
  }},
}};
"""


def _hizmet_testi(hizmet: str, sabit: str, kisa: str) -> str:
    return f"""import {{afterEach, describe, expect, it, vi}} from 'vitest';
import {{{sabit}_ENDPOINT, {hizmet}}} from '@/services/{kisa}';

describe('{hizmet}', () => {{
  afterEach(() => vi.restoreAllMocks());

  it('etkin kayıt listesini ister ve döndürür', async () => {{
    const kayitlar = [
      {{
        public_id: 'kayit-1',
        created_at: '2026-01-02T03:04:05.000Z',
        updated_at: '2026-01-03T03:04:05.000Z',
      }},
    ];
    const fetchMock = vi.spyOn(globalThis, 'fetch').mockResolvedValue(
      new Response(JSON.stringify(kayitlar), {{status: 200, headers: {{'Content-Type': 'application/json'}}}}),
    );
    await expect({hizmet}.listActive()).resolves.toEqual(kayitlar);
    expect(String(fetchMock.mock.calls[0]?.[0]).endsWith({sabit}_ENDPOINT)).toBe(true);
  }});
}});
"""


def sayfa(belge: str, sayfa_adi: str, rota: str, baslik: str | None, izin: str | None) -> None:
    spec, yetenek = kabul_edilmis_belge(belge)
    kisa = _slug(sayfa_adi)
    taban = "".join(parca.title() for parca in kisa.split("-"))
    bilesen, hizmet, kayit, sabit = f"{taban}Page", f"{taban}Service", f"{taban}Kayit", kisa.replace("-", "_").upper()
    sinif = "".join(parca.title() for parca in yetenek.split("-"))
    if re.match(r"^[A-Za-z]:[\\/]", rota):  # Windows'ta Git Bash /notlar değerini dosya yoluna çevirir
        raise UretimHatasi("Rota dosya yoluna çevrildi (Git Bash). Rotayı başında / olmadan yazın: notlar")
    rota = "/" + rota.lstrip("/")
    if not re.fullmatch(r"/(?:[a-z0-9][a-z0-9_-]*)(?:/[a-z0-9][a-z0-9_-]*)*", rota):
        raise UretimHatasi("Rota küçük harf, rakam ve kısa çizgiden oluşmalı (ör. notlar ya da kayit/liste).")
    tipler = (KOK / "app/frontend/src/types/api.d.ts").read_text(encoding="utf-8")
    if f'"{sinif}Response"' not in tipler:
        raise UretimHatasi(
            f"API sözleşmesinde {sinif}Response yok. Önce: python vc.py yeni alan {spec.as_posix()}, "
            "python vc.py sema uret/uygula, python vc.py sozlesme."
        )
    izin = _permission_code(izin or f"{yetenek.replace('-', '_')}:read")

    kayit_yolu = "app/frontend/src/generated/routes.tsx"
    rotalar = (KOK / kayit_yolu).read_text(encoding="utf-8")
    rotalar = _insert_before_marker(rotalar, "// kt-scaffold:imports", f"import {bilesen} from '@/pages/{bilesen}';")
    rota_satiri = (
        f'      <Route path="{rota}" element={{<PermissionRoute permission="{izin}"><{bilesen} /></PermissionRoute>}} />'
    )
    if rota_satiri not in rotalar:
        rotalar = rotalar.replace("{/* kt-scaffold:routes */}", f"{rota_satiri}\n      {{/* kt-scaffold:routes */}}")

    katalog_yolu = "app/frontend/src/locales/tr.json"
    katalog = json.loads((KOK / katalog_yolu).read_text(encoding="utf-8"))
    ekran_basligi = baslik or " ".join(parca.capitalize() for parca in kisa.split("-"))
    metinler = {
        "title": ekran_basligi,
        "listTitle": "Kayıtlar",
        "empty": "Henüz kayıt yok.",
        "columns.created": "Oluşturuldu",
        "columns.updated": "Son güncelleme",
    }
    for ad, deger in metinler.items():
        katalog.setdefault(f"pages.{kisa}.{ad}", deger)

    spec_metni = spec.as_posix()
    dosyalar = {
        f"app/frontend/src/pages/{bilesen}.tsx": _sayfa_kaynagi(spec_metni, bilesen, hizmet, kayit, kisa).encode(),
        f"app/frontend/src/pages/{bilesen}.test.tsx": _sayfa_testi(bilesen, hizmet, kisa, metinler["empty"]).encode(),
        f"app/frontend/src/services/{kisa}.ts": _hizmet_kaynagi(spec_metni, hizmet, kayit, sabit, f"/{yetenek}", sinif).encode(),
        f"app/frontend/src/services/{kisa}.test.ts": _hizmet_testi(hizmet, sabit, kisa).encode(),
        kayit_yolu: rotalar.encode(),
        katalog_yolu: (json.dumps(katalog, indent=2, ensure_ascii=False) + "\n").encode(),
    }
    degisen = yaz(dosyalar, {kayit_yolu, katalog_yolu})
    print("\n".join(f"✓ {yol}" for yol in degisen) or "Değişen dosya yok; sayfa zaten üretilmiş.")
    print(
        f"""
Sıradaki adımlar:
  1. Menüye ekle (src/lib/menu.ts): {{yol: '{rota}', ad: '{ekran_basligi}'}}
  2. Sütunları ve metinleri (src/locales/tr.json, pages.{kisa}.*) gereksinim belgesine ve
     docs/standart/05-metin-ve-dil.md kurallarına göre tamamla; kategorinin yerleşimine uydur.
  3. python vc.py denetle, sonra /vc-gorsel-denetim."""
    )


def main(arguman: list[str]) -> int:
    p = argparse.ArgumentParser(prog="python vc.py yeni", description="Onaylı gereksinim belgesinden başlangıç kodu üretir.")
    alt = p.add_subparsers(dest="tur", required=True)
    a = alt.add_parser("alan", help="arka uç: model, depo, hizmet, şema, uç, testler")
    a.add_argument("belge")
    a.add_argument("--kiracisiz", action="store_true", help="kayıtlar kiracıya bağlı değil")
    a.add_argument("--izin", help="okuma izni (kaynak:eylem); varsayılan <yetenek>:read")
    s = alt.add_parser("sayfa", help="ön yüz: liste sayfası, hizmet, rota, testler")
    s.add_argument("belge")
    s.add_argument("sayfa_adi")
    s.add_argument("rota")
    s.add_argument("--baslik", help="ekrandaki başlık; varsayılan sayfa adından")
    s.add_argument("--izin", help="sayfayı açma izni; varsayılan <yetenek>:read")
    secim = p.parse_args(arguman)
    try:
        if secim.tur == "alan":
            alan(secim.belge, not secim.kiracisiz, secim.izin)
        else:
            sayfa(secim.belge, secim.sayfa_adi, secim.rota, secim.baslik, secim.izin)
    except (UretimHatasi, ValueError) as hata:
        print(f"\n✗ {hata}")
        return 1
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")  # type: ignore[union-attr]
    sys.exit(main(sys.argv[1:]))
