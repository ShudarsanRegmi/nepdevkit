export * from "./types.js";
export * from "./constants.js";
export { BS_ANCHOR_YEAR, AD_ANCHOR_ISO, BS_MONTH_DAYS } from "./monthDays.js";

import { BS_MAX_YEAR, BS_MIN_YEAR, BS_MONTHS_EN, BS_MONTHS_NP } from "./constants.js";
import { BS_ANCHOR_YEAR, BS_MONTH_DAYS } from "./monthDays.js";
import type { BsDate, BsMonthIndex } from "./types.js";

const MS_PER_DAY = 86_400_000;
const AD_ANCHOR_UTC_MS = Date.UTC(1913, 3, 13); // 1913-04-13
const DEVANAGARI_DIGITS = ["०", "१", "२", "३", "४", "५", "६", "७", "८", "९"];

function toDevanagariNum(n: number): string {
  return String(n).replace(/\d/g, (d) => DEVANAGARI_DIGITS[Number(d)]);
}

export function getDaysInBsMonth(year: number, month: BsMonthIndex): number {
  const months = BS_MONTH_DAYS[year];
  if (!months) {
    throw new RangeError(`BS year out of supported range (${BS_MIN_YEAR}-${BS_MAX_YEAR}): ${year}`);
  }
  if (month < 1 || month > 12) {
    throw new RangeError(`BS month must be between 1 and 12, got ${month}`);
  }
  return months[month - 1];
}

export function isValidBsDate(year: number, month: number, day: number): boolean {
  const months = BS_MONTH_DAYS[year];
  if (!months || month < 1 || month > 12 || !Number.isInteger(day)) {
    return false;
  }
  return day >= 1 && day <= months[month - 1];
}

export function toAd(bsDate: BsDate): Date {
  if (!isValidBsDate(bsDate.year, bsDate.month, bsDate.day)) {
    throw new RangeError(`Invalid BS date: ${bsDate.year}-${bsDate.month}-${bsDate.day}`);
  }

  let offsetDays = 0;
  for (let y = BS_ANCHOR_YEAR; y < bsDate.year; y++) {
    for (const d of BS_MONTH_DAYS[y]) {
      offsetDays += d;
    }
  }
  for (let m = 1; m < bsDate.month; m++) {
    offsetDays += BS_MONTH_DAYS[bsDate.year][m - 1];
  }
  offsetDays += bsDate.day - 1;

  return new Date(AD_ANCHOR_UTC_MS + offsetDays * MS_PER_DAY);
}

export function toBs(adDate: Date): BsDate {
  const utcMs = Date.UTC(adDate.getUTCFullYear(), adDate.getUTCMonth(), adDate.getUTCDate());
  let remaining = Math.floor((utcMs - AD_ANCHOR_UTC_MS) / MS_PER_DAY);
  if (remaining < 0) {
    throw new RangeError(`AD date precedes supported anchor (1913-04-13): ${adDate.toISOString()}`);
  }

  for (let y = BS_ANCHOR_YEAR; y <= BS_MAX_YEAR; y++) {
    const months = BS_MONTH_DAYS[y];
    const yearDays = months.reduce((acc, d) => acc + d, 0);
    if (remaining < yearDays) {
      for (let m = 0; m < 12; m++) {
        if (remaining < months[m]) {
          return {
            year: y,
            month: (m + 1) as BsMonthIndex,
            day: remaining + 1,
          };
        }
        remaining -= months[m];
      }
    }
    remaining -= yearDays;
  }

  throw new RangeError(`AD date exceeds supported BS range (max ${BS_MAX_YEAR})`);
}

export function addDays(bsDate: BsDate, days: number): BsDate {
  const ad = toAd(bsDate);
  return toBs(new Date(ad.getTime() + days * MS_PER_DAY));
}

export function getFiscalYear(bsDate: BsDate): string {
  if (!isValidBsDate(bsDate.year, bsDate.month, bsDate.day)) {
    throw new RangeError(`Invalid BS date: ${bsDate.year}-${bsDate.month}-${bsDate.day}`);
  }
  const startYear = bsDate.month >= 4 ? bsDate.year : bsDate.year - 1;
  const endShort = String(startYear + 1).slice(-2);
  return `${startYear}/${endShort}`;
}

export function formatBsDate(bsDate: BsDate, locale: "en" | "np" = "en"): string {
  if (!isValidBsDate(bsDate.year, bsDate.month, bsDate.day)) {
    throw new RangeError(`Invalid BS date: ${bsDate.year}-${bsDate.month}-${bsDate.day}`);
  }
  if (locale === "np") {
    return `${toDevanagariNum(bsDate.year)} ${BS_MONTHS_NP[bsDate.month - 1]} ${toDevanagariNum(bsDate.day)}`;
  }
  return `${bsDate.year} ${BS_MONTHS_EN[bsDate.month - 1]} ${bsDate.day}`;
}
