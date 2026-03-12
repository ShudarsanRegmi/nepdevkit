from .types import District, LocalLevel, LocalLevelType, NepalAddress, Province


def get_provinces() -> list[Province]:
    """Return all 7 provinces of Nepal."""
    raise NotImplementedError("Not implemented yet")


def get_districts_by_province(province_id: int) -> list[District]:
    """Return districts belonging to a province."""
    raise NotImplementedError("Not implemented yet")


def get_local_levels_by_district(district_id: int) -> list[LocalLevel]:
    """Return local levels belonging to a district."""
    raise NotImplementedError("Not implemented yet")


__all__ = [
    "District",
    "LocalLevel",
    "LocalLevelType",
    "NepalAddress",
    "Province",
    "get_districts_by_province",
    "get_local_levels_by_district",
    "get_provinces",
]
