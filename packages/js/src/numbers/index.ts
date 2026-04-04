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

export function formatNepaliNumber(_value: number | string, _locale: DigitLocale = "en"): string {
  throw new Error("Not implemented yet");
}

export function numberToWords(_value: number, _locale: DigitLocale = "en"): string {
  throw new Error("Not implemented yet");
}

export function toDevanagariDigits(_input: string | number): string {
  throw new Error("Not implemented yet");
}

export function toLatinDigits(_input: string): string {
  throw new Error("Not implemented yet");
}
