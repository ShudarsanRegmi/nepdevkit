from dataclasses import dataclass


@dataclass(frozen=True)
class BsDate:
    year: int
    month: int
    day: int


@dataclass(frozen=True)
class CalendarDayMeta:
    bs: BsDate
    ad_day: int
    weekday: str
    tithi: str
    event: str
    is_special_day: bool
    is_holiday: bool
