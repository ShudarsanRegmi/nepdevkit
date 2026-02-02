# NepDevKit

A unified, multi-platform developer toolkit designed to solve Nepal-specific software engineering problems in one place.

---

## Why These Problems Exist

Building software for Nepal comes with a distinct set of engineering challenges that standard global libraries and localization tools do not handle out of the box.

These problems exist because Nepal operates on systems that differ fundamentally from Western defaults:
- **A Non-Fixed Lunar-Solar Calendar:** Bikram Sambat (BS) months vary between 29 and 32 days from year to year, making algorithmic calculation impossible without verified lookup tables. On top of that, Nepal's timezone (`Asia/Kathmandu`, `UTC+05:45`) uses a 45-minute offset that frequently exposes timezone-naive bugs in date libraries.
- **Distinct Numbering, Units, and Governance:** Financial and legal systems rely on the South Asian Lakh/Crore grouping, Nepali fiscal years (running from Shrawan to Ashadh), local land measurement units (Ropani-Aana-Paisa-Daam and Bigha-Kattha-Dhur), and a three-tier federal administrative structure (7 Provinces, 77 Districts, and 753 Local Levels).
- **Local Compliance and Telecom Standards:** Applications routinely need to validate local formats (PAN/VAT, Citizenship, National ID, provincial vehicle plates, telecom carrier prefixes, and NRB-licensed banking metadata) that no international validation library supports.

### The Developer Pain Point

While multiple standalone packages and scripts exist across npm, PyPI, and pub.dev to tackle pieces of this, **nothing brings everything together** in a consistent, cross-platform way. Developers are forced to stitch together disconnected, single-language libraries with inconsistent APIs, outdated datasets, and zero shared standards.

The problem is especially severe with **Nepali dates**. Many existing BS-AD libraries are underworked, unmaintained, or built on incomplete year tables. As a result, they silently produce **false date mappings**—off-by-one-day shifts, wrong month lengths, or broken leap-year boundaries. In real-world applications, a single wrong date mapping cascades into serious consequences: misaligned invoices and fiscal-year reports, corrupted attendance and payroll logs, missed appointment or deadline triggers, and invalid legal or government records.

---

## Our Approach

NepDevKit aims to solve these problems under one roof with a **Single Source of Truth** architecture:

1. **Centralized, Verified Data (`data/`):** All BS-AD calendar tables, administrative divisions, public holidays, bank directories, tax slabs, and unit conversion factors are maintained as validated JSON datasets in one repository.
2. **Cross-Language Consistency (`packages/`):** Rather than re-inventing rules differently in every ecosystem, thin and idiomatic libraries are built from the same verified core:
   - `packages/js` - Core TypeScript/JavaScript library (`@nepdevkit/core`)
   - `packages/react` - Accessible React UI components (`@nepdevkit/react`)
   - `packages/python` - Python package (`nepdevkit`)
   - `packages/dart` - Dart and Flutter packages (`nepdevkit`, `nepdevkit_flutter`)
3. **Automated Validation (`scripts/`):** Data integrity tests and cross-language generators ensure that every platform stays in sync and date mappings remain accurate.

---

## Problems We Are Solving

### 1. Dates, Calendar, and Time
- **Verified BS to AD Conversion:** Extended, cross-checked year tables (1970-2100+ BS) with strict `Asia/Kathmandu` (`+05:45`) timezone safety to eliminate false date mappings.
- **Nepali Fiscal Year (Arthik Barsha):** Reliable calculation of fiscal years (Shrawan 1 to Ashadh end), fiscal quarters (Q1-Q4), and standard formatting (`2082/83`).
- **Public Holidays and Festivals:** A structured, maintained dataset for Nepal government holidays, including province-specific, gender-specific, and community-specific holidays.
- **Date Formatting and Relative Time:** Consistent formatting of BS dates in both English and Devanagari, alongside localized relative time strings.
- **UI Date Pickers and Calendars:** Accessible, modern BS date pickers, date-range pickers, and full calendar components.

### 2. Numbers, Currency, and Measurements
- **South Asian Number Grouping:** Formatting numbers with the Nepali Lakh/Crore comma system (`12,34,567`) instead of Western grouping (`1,234,567`).
- **Number to Words:** Accurate conversion of numbers into both English (`Twelve Thousand Five Hundred Rupees Only`) and Nepali words for invoices, cheques, and billing systems.
- **Devanagari and Latin Digit Conversion:** Seamless conversion and input sanitization between Devanagari and Latin digits.
- **Land Area Conversion:** Accurate conversions between Hill units (`Ropani-Aana-Paisa-Daam`), Terai units (`Bigha-Kattha-Dhur`), and metric/imperial units (`Sq. Ft.`, `Sq. Meter`).
- **Traditional Units:** Standardized conversion for weight and volume units such as `Tola`, `Lal`, `Mana`, `Pathi`, and `Muri`.

### 3. Geography and Addressing
- **Federal Administrative Structure:** Up-to-date, bilingual (Nepali and English) cascading datasets for all 7 Provinces, 77 Districts, 753 Local Levels (Gaupalika, Nagarpalika, Upamahanagarpalika, Mahanagarpalika), and Ward counts.
- **Legacy to Federal Mapping:** Mapping legacy 14 Zones, 75 Districts, and VDCs to the current federal structure for database migrations.
- **Postal and Area Codes:** District/post-office postal codes and landline STD area codes.
- **Address Picker UI Components:** Drop-in, searchable, cascading Province -> District -> Local Level -> Ward selectors.
- **Geographic Boundaries:** Lightweight GeoJSON and TopoJSON boundary files for provinces and districts for maps and delivery-zone checks.

### 4. Validation, Identity, and Telecom
- **Phone Number Parsing and Carrier Detection:** Normalizing `+977`, `00977`, `98...`, `97...`, and `01...` numbers and identifying carriers (NTC, Ncell, Smart, Landline) from number prefixes.
- **Vehicle Number Plates:** Validating and formatting both legacy zonal plates and new provincial embossed number plates.
- **PAN, VAT, and National ID:** Format validation and helpers for 9-digit PAN/VAT numbers, Citizenship formats, and 10-digit National ID (NID) numbers.
- **Banks and Digital Wallets Directory:** Clean metadata for NRB-licensed Class A, B, and C financial institutions and digital wallets (names, short codes, SWIFT/BIC codes).

### 5. Tax, Finance, and E-Commerce
- **Income Tax and SSF Calculators:** Versioned calculators by fiscal year for single/married income tax slabs, 1% Social Security Tax, EPF/CIT deductions, VAT (13%), and TDS.
- **QR Payment Payload Helpers:** Generation and parsing of EMVCo-compliant Nepali QR payment strings (Fonepay / NepalPay).
- **Payment Gateway Helpers:** Standardized signature, payload, and verification utilities for local gateways such as eSewa, Khalti, ConnectIPS, and IME Pay.

---

## Repository Structure

```text
nepdevkit/
├── data/               # Single source of truth (JSON datasets)
│   ├── calendar/       # BS-AD tables, public holidays, fiscal year rules
│   ├── geography/      # Provinces, districts, local levels, postal codes, GeoJSON
│   ├── finance/        # Banks, SWIFT codes, tax slabs, QR specs
│   ├── telecom/        # Carrier prefixes, landline area codes
│   └── units/          # Land area and traditional unit conversion factors
├── packages/
│   ├── js/             # Core TypeScript/JavaScript package
│   ├── react/          # React UI components (date picker, address picker)
│   ├── python/         # Python package
│   └── dart/           # Dart and Flutter packages
├── scripts/            # Data validation and cross-language code generation scripts
├── docs/               # Specifications, data schemas, and contribution guides
└── README.md
```
