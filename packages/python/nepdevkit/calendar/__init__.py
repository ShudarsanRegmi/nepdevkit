from datetime import date, timedelta

from .constants import (
    BS_MAX_YEAR,
    BS_MIN_YEAR,
    BS_MONTHS_EN,
    BS_MONTHS_NP,
    NEPAL_TIMEZONE,
    NEPAL_UTC_OFFSET_MINUTES,
)
from .month_days import AD_ANCHOR_ISO, BS_ANCHOR_YEAR, BS_MONTH_DAYS
from .types import BsDate, CalendarDayMeta

_AD_ANCHOR = date.fromisoformat(AD_ANCHOR_ISO)
_DEVANAGARI_TRANS = str.maketrans("0123456789", "०१२३४५६७८९")


def get_days_in_bs_month(year: int, month: int) -> int:
    """Return the number of days in the given BS year and month (1-12)."""
    if year not in BS_MONTH_DAYS:
        raise ValueError(f"BS year out of supported range ({BS_MIN_YEAR}-{BS_MAX_YEAR}): {year}")
    if not 1 <= month <= 12:
        raise ValueError(f"BS month must be between 1 and 12, got {month}")
    return BS_MONTH_DAYS[year][month - 1]


def is_valid_bs_date(year: int, month: int, day: int) -> bool:
    """Check whether (year, month, day) is a valid Bikram Sambat date."""
    if year not in BS_MONTH_DAYS or not 1 <= month <= 12:
        return False
    return 1 <= day <= BS_MONTH_DAYS[year][month - 1]


def to_ad(bs_date: BsDate) -> date:
    """Convert a Bikram Sambat date to an AD date."""
    if not is_valid_bs_date(bs_date.year, bs_date.month, bs_date.day):
        raise ValueError(f"Invalid BS date: {bs_date}")

    offset_days = 0
    for y in range(BS_ANCHOR_YEAR, bs_date.year):
        offset_days += sum(BS_MONTH_DAYS[y])
    for m in range(1, bs_date.month):
        offset_days += BS_MONTH_DAYS[bs_date.year][m - 1]
    offset_days += bs_date.day - 1

    return _AD_ANCHOR + timedelta(days=offset_days)


def to_bs(ad_date: date) -> BsDate:
    """Convert an AD date to a Bikram Sambat date."""
    remaining = (ad_date - _AD_ANCHOR).days
    if remaining < 0:
        raise ValueError(f"AD date precedes supported anchor ({AD_ANCHOR_ISO}): {ad_date}")

    for y in range(BS_ANCHOR_YEAR, BS_MAX_YEAR + 1):
        year_days = sum(BS_MONTH_DAYS[y])
        if remaining < year_days:
            for m_idx, m_days in enumerate(BS_MONTH_DAYS[y], start=1):
                if remaining < m_days:
                    return BsDate(year=y, month=m_idx, day=remaining + 1)
                remaining -= m_days
        remaining -= year_days

    raise ValueError(f"AD date exceeds supported BS range (max {BS_MAX_YEAR}): {ad_date}")


def add_days(bs_date: BsDate, days: int) -> BsDate:
    """Add (or subtract) days to a BS date."""
    return to_bs(to_ad(bs_date) + timedelta(days=days))


def get_fiscal_year(bs_date: BsDate) -> str:
    """Return the Nepali fiscal year (e.g. '2082/83') for a BS date."""
    if not is_valid_bs_date(bs_date.year, bs_date.month, bs_date.day):
        raise ValueError(f"Invalid BS date: {bs_date}")
    start_year = bs_date.year if bs_date.month >= 4 else bs_date.year - 1
    end_year_short = str(start_year + 1)[-2:]
    return f"{start_year}/{end_year_short}"


def format_bs_date(bs_date: BsDate, locale: str = "en") -> str:
    """Format a BS date in English or Nepali."""
    if not is_valid_bs_date(bs_date.year, bs_date.month, bs_date.day):
        raise ValueError(f"Invalid BS date: {bs_date}")
    if locale == "np":
        y = str(bs_date.year).translate(_DEVANAGARI_TRANS)
        d = str(bs_date.day).translate(_DEVANAGARI_TRANS)
        return f"{y} {BS_MONTHS_NP[bs_date.month - 1]} {d}"
    return f"{bs_date.year} {BS_MONTHS_EN[bs_date.month - 1]} {bs_date.day}"


__all__ = [
    "BS_MAX_YEAR",
    "BS_MIN_YEAR",
    "BS_MONTHS_EN",
    "BS_MONTHS_NP",
    "NEPAL_TIMEZONE",
    "NEPAL_UTC_OFFSET_MINUTES",
    "BsDate",
    "CalendarDayMeta",
    "add_days",
    "format_bs_date",
    "get_days_in_bs_month",
    "get_fiscal_year",
    "is_valid_bs_date",
    "to_ad",
    "to_bs",
]
