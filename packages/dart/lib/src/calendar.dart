import 'month_days.dart';
import 'numbers.dart';

const List<String> bsMonthsEn = [
  'Baishakh',
  'Jestha',
  'Ashadh',
  'Shrawan',
  'Bhadra',
  'Ashwin',
  'Kartik',
  'Mangsir',
  'Poush',
  'Magh',
  'Falgun',
  'Chaitra',
];

const List<String> bsMonthsNp = [
  'वैशाख',
  'जेठ',
  'असार',
  'साउन',
  'भदौ',
  'असोज',
  'कात्तिक',
  'मंसिर',
  'पुस',
  'माघ',
  'फागुन',
  'चैत',
];

class BsDate {
  final int year;
  final int month;
  final int day;

  const BsDate({
    required this.year,
    required this.month,
    required this.day,
  });

  @override
  String toString() =>
      '$year-${month.toString().padLeft(2, '0')}-${day.toString().padLeft(2, '0')}';

  @override
  bool operator ==(Object other) =>
      other is BsDate &&
      other.year == year &&
      other.month == month &&
      other.day == day;

  @override
  int get hashCode => Object.hash(year, month, day);
}

int getDaysInBsMonth(int year, int month) {
  final months = bsMonthDays[year];
  if (months == null) {
    throw RangeError('BS year out of supported range: $year');
  }
  if (month < 1 || month > 12) {
    throw RangeError('BS month must be between 1 and 12: $month');
  }
  return months[month - 1];
}

bool isValidBsDate(int year, int month, int day) {
  final months = bsMonthDays[year];
  if (months == null || month < 1 || month > 12) return false;
  return day >= 1 && day <= months[month - 1];
}

DateTime toAd(BsDate bsDate) {
  if (!isValidBsDate(bsDate.year, bsDate.month, bsDate.day)) {
    throw ArgumentError('Invalid BS date: $bsDate');
  }

  var offsetDays = 0;
  for (var y = bsAnchorYear; y < bsDate.year; y++) {
    for (final d in bsMonthDays[y]!) {
      offsetDays += d;
    }
  }
  for (var m = 1; m < bsDate.month; m++) {
    offsetDays += bsMonthDays[bsDate.year]![m - 1];
  }
  offsetDays += bsDate.day - 1;

  return DateTime.utc(1913, 4, 13).add(Duration(days: offsetDays));
}

BsDate toBs(DateTime adDate) {
  final anchor = DateTime.utc(1913, 4, 13);
  final target = DateTime.utc(adDate.year, adDate.month, adDate.day);
  var remaining = target.difference(anchor).inDays;
  if (remaining < 0) {
    throw RangeError('AD date precedes supported anchor (1913-04-13)');
  }

  for (var y = bsAnchorYear; y <= 2093; y++) {
    final months = bsMonthDays[y]!;
    final yearDays = months.fold<int>(0, (a, b) => a + b);
    if (remaining < yearDays) {
      for (var m = 0; m < 12; m++) {
        if (remaining < months[m]) {
          return BsDate(year: y, month: m + 1, day: remaining + 1);
        }
        remaining -= months[m];
      }
    }
    remaining -= yearDays;
  }

  throw RangeError('AD date exceeds supported BS range');
}

String getFiscalYear(BsDate bsDate) {
  if (!isValidBsDate(bsDate.year, bsDate.month, bsDate.day)) {
    throw ArgumentError('Invalid BS date: $bsDate');
  }
  final startYear = bsDate.month >= 4 ? bsDate.year : bsDate.year - 1;
  final endShort = (startYear + 1).toString().substring(2);
  return '$startYear/$endShort';
}

String formatBsDate(BsDate bsDate, {String locale = 'en'}) {
  if (!isValidBsDate(bsDate.year, bsDate.month, bsDate.day)) {
    throw ArgumentError('Invalid BS date: $bsDate');
  }
  if (locale == 'np') {
    return '${toDevanagariDigits(bsDate.year.toString())} '
        '${bsMonthsNp[bsDate.month - 1]} '
        '${toDevanagariDigits(bsDate.day.toString())}';
  }
  return '${bsDate.year} ${bsMonthsEn[bsDate.month - 1]} ${bsDate.day}';
}
