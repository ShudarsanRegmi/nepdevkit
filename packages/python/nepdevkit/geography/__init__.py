import json
from pathlib import Path

from .types import District, LocalLevel, LocalLevelType, NepalAddress, Province

_DATA_DIR = Path(__file__).resolve().parents[4] / "data" / "geography"


def _load_provinces() -> tuple[Province, ...]:
    with (_DATA_DIR / "provinces.json").open("r", encoding="utf-8") as f:
        rows = json.load(f)
    return tuple(
        Province(
            id=r["id"],
            code=r["code"],
            name=r["name"],
            name_np=r["nameNp"],
            capital=r["capital"],
        )
        for r in rows
    )


def _load_districts() -> tuple[District, ...]:
    with (_DATA_DIR / "districts.json").open("r", encoding="utf-8") as f:
        rows = json.load(f)
    return tuple(
        District(
            id=r["id"],
            province_id=r["provinceId"],
            name=r["name"],
            name_np=r["nameNp"],
            headquarters=r["headquarters"],
        )
        for r in rows
    )


_PROVINCES = _load_provinces()
_DISTRICTS = _load_districts()


def get_provinces() -> tuple[Province, ...]:
    """Return all 7 provinces of Nepal."""
    return _PROVINCES


def get_districts() -> tuple[District, ...]:
    """Return all 77 districts of Nepal."""
    return _DISTRICTS


def get_districts_by_province(province_id: int) -> list[District]:
    """Return districts belonging to a province."""
    return [d for d in _DISTRICTS if d.province_id == province_id]


def search_districts(query: str) -> list[District]:
    """Search districts by English or Nepali name."""
    q = query.strip().lower()
    if not q:
        return []
    return [d for d in _DISTRICTS if q in d.name.lower() or q in d.name_np]


def get_local_levels_by_district(district_id: int) -> list[LocalLevel]:
    """Return local levels belonging to a district (dataset pending)."""
    raise NotImplementedError("Local levels dataset (753 palikas) is not added yet")


__all__ = [
    "District",
    "LocalLevel",
    "LocalLevelType",
    "NepalAddress",
    "Province",
    "get_districts",
    "get_districts_by_province",
    "get_local_levels_by_district",
    "get_provinces",
    "search_districts",
]
