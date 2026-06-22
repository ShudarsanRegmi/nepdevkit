from dataclasses import dataclass
from typing import Literal

DigitLocale = Literal["en", "np"]

_LATIN_TO_DEV = str.maketrans("0123456789", "०१२३४५६७८९")
_DEV_TO_LATIN = str.maketrans("०१२३४५६७८९", "0123456789")

_ROPANI_SQ_FT = 5476.0
_AANA_SQ_FT = _ROPANI_SQ_FT / 16.0
_PAISA_SQ_FT = _AANA_SQ_FT / 4.0
_DAAM_SQ_FT = _PAISA_SQ_FT / 4.0

_BIGHA_SQ_FT = 72900.0
_KATTHA_SQ_FT = _BIGHA_SQ_FT / 20.0
_DHUR_SQ_FT = _KATTHA_SQ_FT / 20.0

_EN_ONES = (
    "Zero", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine",
    "Ten", "Eleven", "Twelve", "Thirteen", "Fourteen", "Fifteen", "Sixteen",
    "Seventeen", "Eighteen", "Nineteen",
)
_EN_TENS = (
    "", "", "Twenty", "Thirty", "Forty", "Fifty", "Sixty", "Seventy", "Eighty", "Ninety",
)

_NP_ONES = (
    "शून्य", "एक", "दुई", "तीन", "चार", "पाँच", "छ", "सात", "आठ", "नौ",
    "दस", "एघार", "बाह्र", "तेह्र", "चौध", "पन्ध्र", "सोह्र", "सत्र", "अठार", "उन्नाइस",
    "बिस", "एक्काइस", "बाइस", "तेइस", "चौबिस", "पच्चिस", "छब्बिस", "सत्ताइस", "अठ्ठाइस", "उनन्तिस",
    "तिस", "एकतिस", "बत्तिस", "तेत्तिस", "चौँतिस", "पैँतिस", "छत्तिस", "सैँतिस", "अठतिस", "उनन्चालिस",
    "चालिस", "एकचालिस", "बयालिस", "त्रिचालिस", "चवालिस", "पैँतालिस", "छयालिस", "सत्चालिस", "अठचालिस", "उनन्चास",
    "पचास", "एकाउन्न", "बाउन्न", "त्रिपन्न", "चउन्न", "पचपन्न", "छपन्न", "सन्ताउन्न", "अन्ठाउन्न", "उनन्साठी",
    "साठी", "एकसाठी", "बैसाठी", "त्रिसठी", "चौँसठी", "पैँसठी", "छैसठी", "सत्सठी", "अठसठी", "उनन्सत्तरी",
    "सत्तरी", "एकहत्तर", "बहत्तर", "त्रिहत्तर", "चौहत्तर", "पचहत्तर", "छहत्तर", "सतहत्तर", "अठहत्तर", "उनासी",
    "असी", "एकासी", "बयासी", "त्रियासी", "चौरासी", "पचासी", "छयासी", "सतासी", "अठासी", "उनान्नब्बे",
    "नब्बे", "एकान्नब्बे", "बयान्नब्बे", "त्रियान्नब्बे", "चौरान्नब्बे", "पन्चान्नब्बे", "छयान्नब्बे", "सन्तान्नब्बे", "अन्ठान्नब्बे", "उनान्सय",
)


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


def to_devanagari_digits(value: str | int) -> str:
    """Convert Latin digits (0-9) to Devanagari digits."""
    return str(value).translate(_LATIN_TO_DEV)


def to_latin_digits(value: str) -> str:
    """Convert Devanagari digits to Latin digits (0-9)."""
    return value.translate(_DEV_TO_LATIN)


def format_nepali_number(value: int | float | str, locale: DigitLocale = "en") -> str:
    """Format a number using South Asian (Lakh/Crore) grouping."""
    raw = to_latin_digits(str(value).strip())
    if not raw:
        raise ValueError("Empty number value")

    sign = ""
    if raw[0] in ("-", "+"):
        sign = "-" if raw[0] == "-" else ""
        raw = raw[1:]

    if "." in raw:
        int_part, dec_part = raw.split(".", 1)
    else:
        int_part, dec_part = raw, ""

    if len(int_part) > 3:
        last_three = int_part[-3:]
        rest = int_part[:-3]
        groups: list[str] = []
        while len(rest) > 2:
            groups.append(rest[-2:])
            rest = rest[:-2]
        if rest:
            groups.append(rest)
        grouped = ",".join(reversed(groups)) + "," + last_three
    else:
        grouped = int_part

    result = f"{sign}{grouped}" + (f".{dec_part}" if dec_part else "")
    return to_devanagari_digits(result) if locale == "np" else result


def _two_digits_en(n: int) -> str:
    if n < 20:
        return _EN_ONES[n]
    tens, ones = divmod(n, 10)
    return _EN_TENS[tens] + (f" {_EN_ONES[ones]}" if ones else "")


def _three_digits_en(n: int) -> str:
    hundreds, rem = divmod(n, 100)
    parts: list[str] = []
    if hundreds:
        parts.append(f"{_EN_ONES[hundreds]} Hundred")
    if rem:
        parts.append(_two_digits_en(rem))
    return " ".join(parts)


def number_to_words(value: int | float, locale: DigitLocale = "en") -> str:
    """Convert an integer (up to Kharab) into English or Nepali words."""
    n = int(value)
    if n == 0:
        return _NP_ONES[0] if locale == "np" else _EN_ONES[0]

    prefix = ("ऋण " if locale == "np" else "Minus ") if n < 0 else ""
    n = abs(n)

    scales = (
        (10**11, "खरब" if locale == "np" else "Kharab"),
        (10**9, "अर्ब" if locale == "np" else "Arab"),
        (10**7, "करोड" if locale == "np" else "Crore"),
        (10**5, "लाख" if locale == "np" else "Lakh"),
        (10**3, "हजार" if locale == "np" else "Thousand"),
    )

    parts: list[str] = []
    for divisor, label in scales:
        chunk, n = divmod(n, divisor)
        if chunk:
            chunk_word = _NP_ONES[chunk] if locale == "np" else _two_digits_en(chunk)
            parts.append(f"{chunk_word} {label}")

    if n:
        if locale == "np":
            hundreds, rem = divmod(n, 100)
            if hundreds:
                parts.append(f"{_NP_ONES[hundreds]} सय")
            if rem:
                parts.append(_NP_ONES[rem])
        else:
            parts.append(_three_digits_en(n))

    return prefix + " ".join(parts)


def hill_to_sq_ft(area: LandAreaHill) -> float:
    """Convert Ropani-Aana-Paisa-Daam to square feet."""
    return (
        area.ropani * _ROPANI_SQ_FT
        + area.aana * _AANA_SQ_FT
        + area.paisa * _PAISA_SQ_FT
        + area.daam * _DAAM_SQ_FT
    )


def terai_to_sq_ft(area: LandAreaTerai) -> float:
    """Convert Bigha-Kattha-Dhur to square feet."""
    return (
        area.bigha * _BIGHA_SQ_FT
        + area.kattha * _KATTHA_SQ_FT
        + area.dhur * _DHUR_SQ_FT
    )


def sq_ft_to_hill(sq_ft: float) -> LandAreaHill:
    """Convert square feet to Ropani-Aana-Paisa-Daam."""
    ropani = int(sq_ft // _ROPANI_SQ_FT)
    rem = sq_ft - ropani * _ROPANI_SQ_FT
    aana = int(rem // _AANA_SQ_FT)
    rem -= aana * _AANA_SQ_FT
    paisa = int(rem // _PAISA_SQ_FT)
    rem -= paisa * _PAISA_SQ_FT
    daam = round(rem / _DAAM_SQ_FT, 4)
    return LandAreaHill(ropani=ropani, aana=aana, paisa=paisa, daam=daam)


def sq_ft_to_terai(sq_ft: float) -> LandAreaTerai:
    """Convert square feet to Bigha-Kattha-Dhur."""
    bigha = int(sq_ft // _BIGHA_SQ_FT)
    rem = sq_ft - bigha * _BIGHA_SQ_FT
    kattha = int(rem // _KATTHA_SQ_FT)
    rem -= kattha * _KATTHA_SQ_FT
    dhur = round(rem / _DHUR_SQ_FT, 4)
    return LandAreaTerai(bigha=bigha, kattha=kattha, dhur=dhur)


__all__ = [
    "DigitLocale",
    "LandAreaHill",
    "LandAreaTerai",
    "format_nepali_number",
    "hill_to_sq_ft",
    "number_to_words",
    "sq_ft_to_hill",
    "sq_ft_to_terai",
    "terai_to_sq_ft",
    "to_devanagari_digits",
    "to_latin_digits",
]
