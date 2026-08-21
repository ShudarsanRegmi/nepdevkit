const List<String> _devDigits = [
  '०',
  '१',
  '२',
  '३',
  '४',
  '५',
  '६',
  '७',
  '८',
  '९',
];

String toDevanagariDigits(String input) {
  return input.replaceAllMapped(
    RegExp(r'\d'),
    (m) => _devDigits[int.parse(m.group(0)!)],
  );
}

String toLatinDigits(String input) {
  return input.replaceAllMapped(
    RegExp(r'[०-९]'),
    (m) => _devDigits.indexOf(m.group(0)!).toString(),
  );
}

String formatNepaliNumber(String value, {String locale = 'en'}) {
  var raw = toLatinDigits(value.trim());
  if (raw.isEmpty) {
    throw ArgumentError('Empty number value');
  }

  var sign = '';
  if (raw.startsWith('-') || raw.startsWith('+')) {
    sign = raw.startsWith('-') ? '-' : '';
    raw = raw.substring(1);
  }

  final dotIdx = raw.indexOf('.');
  final intPart = dotIdx == -1 ? raw : raw.substring(0, dotIdx);
  final decPart = dotIdx == -1 ? '' : raw.substring(dotIdx + 1);

  var grouped = intPart;
  if (intPart.length > 3) {
    final lastThree = intPart.substring(intPart.length - 3);
    var rest = intPart.substring(0, intPart.length - 3);
    final groups = <String>[];
    while (rest.length > 2) {
      groups.insert(0, rest.substring(rest.length - 2));
      rest = rest.substring(0, rest.length - 2);
    }
    if (rest.isNotEmpty) {
      groups.insert(0, rest);
    }
    grouped = '${groups.join(',')},$lastThree';
  }

  final formatted = '$sign$grouped${decPart.isNotEmpty ? '.$decPart' : ''}';
  return locale == 'np' ? toDevanagariDigits(formatted) : formatted;
}
