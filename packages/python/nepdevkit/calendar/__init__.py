from datetime import date

from .constants import (
    BS_MAX_YEAR,
    BS_MIN_YEAR,
    BS_MONTHS_EN,
    BS_MONTHS_NP,
    NEPAL_TIMEZONE,
    NEPAL_UTC_OFFSET_MINUTES,
)
from .types import BsDate, CalendarDayMeta


def to_ad(bs_date: BsDate) -> date:
    """Convert a Bikram Sambat date to an AD date."""
    raise NotImplementedError("Not implemented yet")


def to_bs(ad_date: date) -> BsDate:
    """Convert an AD date to a Bikram Sambat date."""
    raise NotImplementedError("Not implemented yet")


__all__ = [
    "BS_MAX_YEAR",
    "BS_MIN_YEAR",
    "BS_MONTHS_EN",
    "BS_MONTHS_NP",
    "NEPAL_TIMEZONE",
    "NEPAL_UTC_OFFSET_MINUTES",
    "BsDate",
    "CalendarDayMeta",
    "to_ad",
    "to_bs",
]
