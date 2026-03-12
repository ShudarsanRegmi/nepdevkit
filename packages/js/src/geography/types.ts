export type LocalLevelType =
  | "Mahanagarpalika"
  | "Upamahanagarpalika"
  | "Nagarpalika"
  | "Gaupalika";

export interface Province {
  id: number;
  code: string;
  name: string;
  nameNp: string;
  capital: string;
}

export interface District {
  id: number;
  provinceId: number;
  name: string;
  nameNp: string;
  headquarters: string;
}

export interface LocalLevel {
  id: number;
  districtId: number;
  type: LocalLevelType;
  name: string;
  nameNp: string;
  wards: number;
}

export interface NepalAddress {
  provinceId: number;
  districtId: number;
  localLevelId: number;
  ward: number;
  tole?: string;
}
