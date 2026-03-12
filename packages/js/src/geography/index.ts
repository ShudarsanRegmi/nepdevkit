export * from "./types.js";

import type { District, LocalLevel, Province } from "./types.js";

export function getProvinces(): Province[] {
  throw new Error("Not implemented yet");
}

export function getDistrictsByProvince(_provinceId: number): District[] {
  throw new Error("Not implemented yet");
}

export function getLocalLevelsByDistrict(_districtId: number): LocalLevel[] {
  throw new Error("Not implemented yet");
}
