import React, { useMemo, useState } from "react";
import {
  BS_MAX_YEAR,
  BS_MIN_YEAR,
  BS_MONTHS_EN,
  BS_MONTHS_NP,
  getDaysInBsMonth,
  toAd,
  toDevanagariDigits,
  type BsDate,
  type BsMonthIndex,
} from "@nepdevkit/core";

export interface BsDatePickerProps {
  value?: BsDate | null;
  onChange?: (date: BsDate | null) => void;
  locale?: "en" | "np";
  minDate?: BsDate;
  maxDate?: BsDate;
  disabled?: boolean;
  className?: string;
}

const WEEKDAYS_EN = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"] as const;
const WEEKDAYS_NP = ["आइत", "सोम", "मंगल", "बुध", "बिही", "शुक्र", "शनि"] as const;

function compareBsDates(a: BsDate, b: BsDate): number {
  if (a.year !== b.year) return a.year - b.year;
  if (a.month !== b.month) return a.month - b.month;
  return a.day - b.day;
}

export function BsDatePicker({
  value = null,
  onChange,
  locale = "en",
  minDate,
  maxDate,
  disabled = false,
  className,
}: BsDatePickerProps): React.ReactElement {
  const initialYear = value?.year ?? 2082;
  const initialMonth: BsMonthIndex = value?.month ?? 1;

  const [viewYear, setViewYear] = useState<number>(initialYear);
  const [viewMonth, setViewMonth] = useState<BsMonthIndex>(initialMonth);

  const calendarCells = useMemo(() => {
    const totalDays = getDaysInBsMonth(viewYear, viewMonth);
    const firstAd = toAd({ year: viewYear, month: viewMonth, day: 1 });
    const startWeekday = firstAd.getUTCDay();

    const cells: Array<number | null> = [];
    for (let i = 0; i < startWeekday; i++) cells.push(null);
    for (let d = 1; d <= totalDays; d++) cells.push(d);
    return cells;
  }, [viewYear, viewMonth]);

  const monthNames = locale === "np" ? BS_MONTHS_NP : BS_MONTHS_EN;
  const weekdays = locale === "np" ? WEEKDAYS_NP : WEEKDAYS_EN;

  const handlePrevMonth = () => {
    if (viewMonth === 1) {
      if (viewYear > BS_MIN_YEAR) {
        setViewYear((y) => y - 1);
        setViewMonth(12);
      }
    } else {
      setViewMonth((m) => (m - 1) as BsMonthIndex);
    }
  };

  const handleNextMonth = () => {
    if (viewMonth === 12) {
      if (viewYear < BS_MAX_YEAR) {
        setViewYear((y) => y + 1);
        setViewMonth(1);
      }
    } else {
      setViewMonth((m) => (m + 1) as BsMonthIndex);
    }
  };

  const isDayDisabled = (day: number): boolean => {
    if (disabled) return true;
    const candidate: BsDate = { year: viewYear, month: viewMonth, day };
    if (minDate && compareBsDates(candidate, minDate) < 0) return true;
    if (maxDate && compareBsDates(candidate, maxDate) > 0) return true;
    return false;
  };

  return (
    <div className={className} role="group" aria-label="Bikram Sambat Date Picker">
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
        <button type="button" onClick={handlePrevMonth} disabled={disabled} aria-label="Previous Month">
          &lt;
        </button>
        <span>
          {monthNames[viewMonth - 1]}{" "}
          {locale === "np" ? toDevanagariDigits(viewYear) : viewYear}
        </span>
        <button type="button" onClick={handleNextMonth} disabled={disabled} aria-label="Next Month">
          &gt;
        </button>
      </div>

      <div style={{ display: "grid", gridTemplateColumns: "repeat(7, 1fr)", gap: "4px" }}>
        {weekdays.map((day) => (
          <div key={day} style={{ textAlign: "center", fontWeight: 600 }}>
            {day}
          </div>
        ))}
        {calendarCells.map((day, idx) => {
          if (day === null) {
            return <div key={`empty-${idx}`} />;
          }
          const selected =
            value?.year === viewYear && value?.month === viewMonth && value?.day === day;
          return (
            <button
              key={day}
              type="button"
              disabled={isDayDisabled(day)}
              aria-pressed={selected}
              onClick={() => onChange?.({ year: viewYear, month: viewMonth, day })}
            >
              {locale === "np" ? toDevanagariDigits(day) : day}
            </button>
          );
        })}
      </div>
    </div>
  );
}
