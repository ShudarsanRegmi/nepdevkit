from dataclasses import dataclass
from typing import Literal

DigitLocale = Literal["en", "np"]


@dataclass(frozen=True)
class LandAreaHill:
    ropani: int
    aana: int
    paisa: int
    daam: float


@dataclass(frozen=True)
class LandAreaTerai:
    bigha: int
    kattha: int
    dhur: float


def format_nepali_number(value: int | float | str, locale: DigitLocale = "en") -> str:
    """Format a number using South Asian (Lakh/Crore) grouping."""
    raise NotImplementedError("Not implemented yet")


def number_to_words(value: int | float, locale: DigitLocale = "en") -> str:
    """Convert a number into English or Nepali words."""
    raise NotImplementedError("Not implemented yet")


def to_devanagari_digits(value: str | int) -> str:
    """Convert Latin digits (0-9) to Devanagari digits."""
    raise NotImplementedError("Not implemented yet")


def to_latin_digits(value: str) -> str:
    """Convert Devanagari digits to Latin digits (0-9)."""
    raise NotImplementedError("Not implemented yet")


__all__ = [
    "DigitLocale",
    "LandAreaHill",
    "LandAreaTerai",
    "format_nepali_number",
    "number_to_words",
    "to_devanagari_digits",
    "to_latin_digits",
]
