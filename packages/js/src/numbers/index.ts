export type DigitLocale = "en" | "np";

export interface LandAreaHill {
  ropani: number;
  aana: number;
  paisa: number;
  daam: number;
}

export interface LandAreaTerai {
  bigha: number;
  kattha: number;
  dhur: number;
}

const DEV_DIGITS = ["०", "१", "२", "३", "४", "५", "६", "७", "८", "९"];

const ROPANI_SQ_FT = 5476;
const AANA_SQ_FT = ROPANI_SQ_FT / 16;
const PAISA_SQ_FT = AANA_SQ_FT / 4;
const DAAM_SQ_FT = PAISA_SQ_FT / 4;

const BIGHA_SQ_FT = 72900;
const KATTHA_SQ_FT = BIGHA_SQ_FT / 20;
const DHUR_SQ_FT = KATTHA_SQ_FT / 20;

const EN_ONES = [
  "Zero", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine",
  "Ten", "Eleven", "Twelve", "Thirteen", "Fourteen", "Fifteen", "Sixteen",
  "Seventeen", "Eighteen", "Nineteen",
];
const EN_TENS = [
  "", "", "Twenty", "Thirty", "Forty", "Fifty", "Sixty", "Seventy", "Eighty", "Ninety",
];

export function toDevanagariDigits(input: string | number): string {
  return String(input).replace(/\d/g, (d) => DEV_DIGITS[Number(d)]);
}

export function toLatinDigits(input: string): string {
  return input.replace(/[०-९]/g, (d) => String(DEV_DIGITS.indexOf(d)));
}

export function formatNepaliNumber(value: number | string, locale: DigitLocale = "en"): string {
  let raw = toLatinDigits(String(value).trim());
  if (!raw) {
    throw new Error("Empty number value");
  }

  let sign = "";
  if (raw.startsWith("-") || raw.startsWith("+")) {
    sign = raw.startsWith("-") ? "-" : "";
    raw = raw.slice(1);
  }

  const [intPart, decPart] = raw.split(".", 2);
  let grouped = intPart;
  if (intPart.length > 3) {
    const lastThree = intPart.slice(-3);
    let rest = intPart.slice(0, -3);
    const groups: string[] = [];
    while (rest.length > 2) {
      groups.unshift(rest.slice(-2));
      rest = rest.slice(0, -2);
    }
    if (rest) {
      groups.unshift(rest);
    }
    grouped = `${groups.join(",")},${lastThree}`;
  }

  const formatted = `${sign}${grouped}${decPart !== undefined ? `.${decPart}` : ""}`;
  return locale === "np" ? toDevanagariDigits(formatted) : formatted;
}

function twoDigitsEn(n: number): string {
  if (n < 20) return EN_ONES[n];
  const tens = Math.floor(n / 10);
  const ones = n % 10;
  return ones ? `${EN_TENS[tens]} ${EN_ONES[ones]}` : EN_TENS[tens];
}

function threeDigitsEn(n: number): string {
  const hundreds = Math.floor(n / 100);
  const rem = n % 100;
  const parts: string[] = [];
  if (hundreds) parts.push(`${EN_ONES[hundreds]} Hundred`);
  if (rem) parts.push(twoDigitsEn(rem));
  return parts.join(" ");
}

export function numberToWords(value: number, locale: DigitLocale = "en"): string {
  let n = Math.trunc(value);
  if (n === 0) return locale === "np" ? "शून्य" : "Zero";

  const prefix = n < 0 ? (locale === "np" ? "ऋण " : "Minus ") : "";
  n = Math.abs(n);

  const scales: Array<[number, string]> = [
    [1e11, locale === "np" ? "खरब" : "Kharab"],
    [1e9, locale === "np" ? "अर्ब" : "Arab"],
    [1e7, locale === "np" ? "करोड" : "Crore"],
    [1e5, locale === "np" ? "लाख" : "Lakh"],
    [1e3, locale === "np" ? "हजार" : "Thousand"],
  ];

  const parts: string[] = [];
  for (const [divisor, label] of scales) {
    const chunk = Math.floor(n / divisor);
    n %= divisor;
    if (chunk) {
      parts.push(`${locale === "np" ? toDevanagariDigits(chunk) : twoDigitsEn(chunk)} ${label}`);
    }
  }
  if (n) {
    parts.push(locale === "np" ? toDevanagariDigits(n) : threeDigitsEn(n));
  }
  return prefix + parts.join(" ");
}

export function hillToSqFt(area: LandAreaHill): number {
  return (
    area.ropani * ROPANI_SQ_FT +
    area.aana * AANA_SQ_FT +
    area.paisa * PAISA_SQ_FT +
    area.daam * DAAM_SQ_FT
  );
}

export function teraiToSqFt(area: LandAreaTerai): number {
  return (
    area.bigha * BIGHA_SQ_FT +
    area.kattha * KATTHA_SQ_FT +
    area.dhur * DHUR_SQ_FT
  );
}

export function sqFtToHill(sqFt: number): LandAreaHill {
  const ropani = Math.floor(sqFt / ROPANI_SQ_FT);
  let rem = sqFt - ropani * ROPANI_SQ_FT;
  const aana = Math.floor(rem / AANA_SQ_FT);
  rem -= aana * AANA_SQ_FT;
  const paisa = Math.floor(rem / PAISA_SQ_FT);
  rem -= paisa * PAISA_SQ_FT;
  const daam = Number((rem / DAAM_SQ_FT).toFixed(4));
  return { ropani, aana, paisa, daam };
}

export function sqFtToTerai(sqFt: number): LandAreaTerai {
  const bigha = Math.floor(sqFt / BIGHA_SQ_FT);
  let rem = sqFt - bigha * BIGHA_SQ_FT;
  const kattha = Math.floor(rem / KATTHA_SQ_FT);
  rem -= kattha * KATTHA_SQ_FT;
  const dhur = Number((rem / DHUR_SQ_FT).toFixed(4));
  return { bigha, kattha, dhur };
}
