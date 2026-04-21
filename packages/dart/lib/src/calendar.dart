class BsDate {
  final int year;
  final int month;
  final int day;

  const BsDate({
    required this.year,
    required this.month,
    required this.day,
  });
}

DateTime toAd(BsDate bsDate) {
  throw UnimplementedError('toAd is not implemented yet');
}

BsDate toBs(DateTime adDate) {
  throw UnimplementedError('toBs is not implemented yet');
}
