import { toLatinDigits } from "../numbers/index.js";

export type TelecomCarrier = "NTC" | "NCELL" | "SMART" | "LANDLINE" | "UNKNOWN";

export interface BankInfo {
  code: string;
  name: string;
  swift: string;
}

const MOBILE_PREFIXES: Record<"NTC" | "NCELL" | "SMART", readonly string[]> = {
  NTC: ["984", "985", "986", "974", "975", "976"],
  NCELL: ["980", "981", "982", "970"],
  SMART: ["961", "962", "988"],
};

const MOBILE_RE = /^9[678]\d{8}$/;
const LANDLINE_RE = /^0[1-9]\d{6,7}$/;
const PAN_RE = /^\d{9}$/;
const ZONAL_PLATE_RE = /^[A-Za-z]{2,3}\s+\d{1,2}\s+[A-Za-z]{2,3}\s+\d{1,4}$/;
const PROVINCE_PLATE_RE = /^[A-Za-z]+\s+\d{2}-\d{3}\s+[A-Za-z]{2,3}\s+\d{1,4}$/;

const CLASS_A_BANKS: readonly BankInfo[] = [
  { code: "NABIL", name: "Nabil Bank Limited", swift: "NARBNPKA" },
  { code: "NIMB", name: "Nepal Investment Mega Bank Limited", swift: "NIBLNPKT" },
  { code: "SCB", name: "Standard Chartered Bank Nepal Limited", swift: "SCBLNPKA" },
  { code: "HBL", name: "Himalayan Bank Limited", swift: "HIMANPKA" },
  { code: "NSBI", name: "Nepal SBI Bank Limited", swift: "NSBINPKA" },
  { code: "EBL", name: "Everest Bank Limited", swift: "EVBLNPKA" },
  { code: "NICA", name: "NIC Asia Bank Limited", swift: "NICENPKA" },
  { code: "GBIME", name: "Global IME Bank Limited", swift: "GLBBNPKA" },
];

export function normalizeNepalPhone(phone: string): string {
  let cleaned = toLatinDigits(phone.trim()).replace(/[\s\-()]+/g, "");
  if (cleaned.startsWith("+977")) {
    cleaned = cleaned.slice(4);
  } else if (cleaned.startsWith("00977")) {
    cleaned = cleaned.slice(5);
  } else if (cleaned.startsWith("977") && cleaned.length > 10) {
    cleaned = cleaned.slice(3);
  }
  return cleaned;
}

export function isValidNepalPhone(phone: string): boolean {
  const normalized = normalizeNepalPhone(phone);
  return MOBILE_RE.test(normalized) || LANDLINE_RE.test(normalized);
}

export function detectCarrier(phone: string): TelecomCarrier {
  const normalized = normalizeNepalPhone(phone);
  if (MOBILE_RE.test(normalized)) {
    const prefix = normalized.slice(0, 3);
    for (const [carrier, prefixes] of Object.entries(MOBILE_PREFIXES)) {
      if (prefixes.includes(prefix)) {
        return carrier as TelecomCarrier;
      }
    }
    return "UNKNOWN";
  }
  if (LANDLINE_RE.test(normalized)) {
    return "LANDLINE";
  }
  return "UNKNOWN";
}

export function isValidPanVat(pan: string): boolean {
  return PAN_RE.test(toLatinDigits(pan.trim()));
}

export function isValidVehiclePlate(plate: string): boolean {
  const cleaned = toLatinDigits(plate.trim()).replace(/\s+/g, " ");
  return ZONAL_PLATE_RE.test(cleaned) || PROVINCE_PLATE_RE.test(cleaned);
}

export function getBanks(): readonly BankInfo[] {
  return CLASS_A_BANKS;
}

export function findBankBySwift(swift: string): BankInfo | undefined {
  const target = swift.trim().toUpperCase();
  return CLASS_A_BANKS.find((bank) => bank.swift === target);
}
