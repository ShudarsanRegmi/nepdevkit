# Bikram Sambat Calendar Specification

## Range and Anchor
- **Supported Range:** `1970 BS` to `2093 BS` (`124` years).
- **Anchor Mapping:** `1970-01-01 BS` corresponds to `1913-04-13 AD`.
- **Timezone:** `Asia/Kathmandu` (`UTC+05:45`, 345 minutes).

## Conversion Model
- All BS <-> AD conversions use day-offset arithmetic from the `1970-01-01 BS` / `1913-04-13 AD` anchor against the verified month-length table in `data/calendar/bs-month-days.json`.
- Date-only conversions operate on calendar dates without local timezone shifts.
- Nepali Fiscal Year (*Arthik Barsha*) starts on **Shrawan 1** (month 4) and ends on the last day of **Ashadh** (month 3).
