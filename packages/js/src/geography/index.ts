export * from "./types.js";

import type { District, LocalLevel, Province } from "./types.js";

export const PROVINCES: readonly Province[] = [
  { id: 1, code: "NP-P1", name: "Koshi", nameNp: "कोशी", capital: "Biratnagar" },
  { id: 2, code: "NP-P2", name: "Madhesh", nameNp: "मधेश", capital: "Janakpur" },
  { id: 3, code: "NP-P3", name: "Bagmati", nameNp: "बागमती", capital: "Hetauda" },
  { id: 4, code: "NP-P4", name: "Gandaki", nameNp: "गण्डकी", capital: "Pokhara" },
  { id: 5, code: "NP-P5", name: "Lumbini", nameNp: "लुम्बिनी", capital: "Deukhuri" },
  { id: 6, code: "NP-P6", name: "Karnali", nameNp: "कर्णाली", capital: "Birendranagar" },
  { id: 7, code: "NP-P7", name: "Sudurpashchim", nameNp: "सुदूरपश्चिम", capital: "Godawari" },
];

export function getProvinces(): readonly Province[] {
  return PROVINCES;
}

export function getProvinceById(id: number): Province | undefined {
  return PROVINCES.find((p) => p.id === id);
}

export function getDistrictsByProvince(
  districts: readonly District[],
  provinceId: number,
): District[] {
  return districts.filter((d) => d.provinceId === provinceId);
}

export function searchDistricts(districts: readonly District[], query: string): District[] {
  const q = query.trim().toLowerCase();
  if (!q) return [];
  return districts.filter(
    (d) => d.name.toLowerCase().includes(q) || d.nameNp.includes(q),
  );
}

export function getLocalLevelsByDistrict(_districtId: number): LocalLevel[] {
  throw new Error("Local levels dataset (753 palikas) is not added yet");
}
