from dataclasses import dataclass
import re
from typing import Literal

from ..numbers import to_latin_digits

TelecomCarrier = Literal["NTC", "NCELL", "SMART", "LANDLINE", "UNKNOWN"]

_MOBILE_PREFIXES: dict[TelecomCarrier, tuple[str, ...]] = {
    "NTC": ("984", "985", "986", "974", "975", "976"),
    "NCELL": ("980", "981", "982", "970"),
    "SMART": ("961", "962", "988"),
}

_MOBILE_RE = re.compile(r"^9[678]\d{8}$")
_LANDLINE_RE = re.compile(r"^0[1-9]\d{6,7}$")
_PAN_RE = re.compile(r"^\d{9}$")
_ZONAL_PLATE_RE = re.compile(r"^[A-Za-z]{2,3}\s+\d{1,2}\s+[A-Za-z]{2,3}\s+\d{1,4}$")
_PROVINCE_PLATE_RE = re.compile(
    r"^[A-Za-z]+\s+\d{2}-\d{3}\s+[A-Za-z]{2,3}\s+\d{1,4}$"
)


@dataclass(frozen=True)
class BankInfo:
    code: str
    name: str
    swift: str


_CLASS_A_BANKS: tuple[BankInfo, ...] = (
    BankInfo("NABIL", "Nabil Bank Limited", "NARBNPKA"),
    BankInfo("NIMB", "Nepal Investment Mega Bank Limited", "NIBLNPKT"),
    BankInfo("SCB", "Standard Chartered Bank Nepal Limited", "SCBLNPKA"),
    BankInfo("HBL", "Himalayan Bank Limited", "HIMANPKA"),
    BankInfo("NSBI", "Nepal SBI Bank Limited", "NSBINPKA"),
    BankInfo("EBL", "Everest Bank Limited", "EVBLNPKA"),
    BankInfo("NICA", "NIC Asia Bank Limited", "NICENPKA"),
    BankInfo("GBIME", "Global IME Bank Limited", "GLBBNPKA"),
)


def normalize_nepal_phone(phone: str) -> str:
    """Normalize a Nepal phone number to local digits without country code."""
    cleaned = re.sub(r"[\s\-()]+", "", to_latin_digits(phone.strip()))
    if cleaned.startswith("+977"):
        cleaned = cleaned[4:]
    elif cleaned.startswith("00977"):
        cleaned = cleaned[5:]
    elif cleaned.startswith("977") and len(cleaned) > 10:
        cleaned = cleaned[3:]
    return cleaned


def is_valid_nepal_phone(phone: str) -> bool:
    """Validate a Nepal mobile or landline phone number."""
    normalized = normalize_nepal_phone(phone)
    return bool(_MOBILE_RE.match(normalized) or _LANDLINE_RE.match(normalized))


def detect_carrier(phone: str) -> TelecomCarrier:
    """Detect the telecom carrier from a Nepal phone number."""
    normalized = normalize_nepal_phone(phone)
    if _MOBILE_RE.match(normalized):
        prefix = normalized[:3]
        for carrier, prefixes in _MOBILE_PREFIXES.items():
            if prefix in prefixes:
                return carrier
        return "UNKNOWN"
    if _LANDLINE_RE.match(normalized):
        return "LANDLINE"
    return "UNKNOWN"


def is_valid_pan_vat(pan: str) -> bool:
    """Validate a 9-digit Nepal PAN/VAT number."""
    cleaned = to_latin_digits(pan.strip())
    return bool(_PAN_RE.match(cleaned))


def is_valid_vehicle_plate(plate: str) -> bool:
    """Validate a Nepal zonal or provincial vehicle number plate."""
    cleaned = re.sub(r"\s+", " ", to_latin_digits(plate.strip()))
    return bool(_ZONAL_PLATE_RE.match(cleaned) or _PROVINCE_PLATE_RE.match(cleaned))


def get_banks() -> tuple[BankInfo, ...]:
    """Return metadata for supported NRB Class-A commercial banks."""
    return _CLASS_A_BANKS


def find_bank_by_swift(swift: str) -> BankInfo | None:
    """Find a bank by its SWIFT/BIC code (case-insensitive)."""
    target = swift.strip().upper()
    for bank in _CLASS_A_BANKS:
        if bank.swift == target:
            return bank
    return None


__all__ = [
    "BankInfo",
    "TelecomCarrier",
    "detect_carrier",
    "find_bank_by_swift",
    "get_banks",
    "is_valid_nepal_phone",
    "is_valid_pan_vat",
    "is_valid_vehicle_plate",
    "normalize_nepal_phone",
]
