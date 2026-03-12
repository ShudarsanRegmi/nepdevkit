from dataclasses import dataclass
from typing import Literal

LocalLevelType = Literal[
    "Mahanagarpalika",
    "Upamahanagarpalika",
    "Nagarpalika",
    "Gaupalika",
]


@dataclass(frozen=True)
class Province:
    id: int
    code: str
    name: str
    name_np: str
    capital: str


@dataclass(frozen=True)
class District:
    id: int
    province_id: int
    name: str
    name_np: str
    headquarters: str


@dataclass(frozen=True)
class LocalLevel:
    id: int
    district_id: int
    type: LocalLevelType
    name: str
    name_np: str
    wards: int


@dataclass(frozen=True)
class NepalAddress:
    province_id: int
    district_id: int
    local_level_id: int
    ward: int
    tole: str | None = None
