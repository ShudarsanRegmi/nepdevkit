export type BsMonthIndex = 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12;

export interface BsDate {
  year: number;
  month: BsMonthIndex;
  day: number;
}

export interface CalendarDayMeta {
  bs: BsDate;
  adDay: number;
  weekday: string;
  tithi: string;
  event: string;
  isSpecialDay: boolean;
  isHoliday: boolean;
}
