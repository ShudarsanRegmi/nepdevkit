export * from "./types.js";
export * from "./constants.js";

// Base placeholders for BS <-> AD conversion and calendar queries.
// Will be backed by verified lookup tables generated from data/calendar/years/.
import type { BsDate } from "./types.js";

export function toAd(_bsDate: BsDate): Date {
  throw new Error("Not implemented yet");
}

export function toBs(_adDate: Date): BsDate {
  throw new Error("Not implemented yet");
}
