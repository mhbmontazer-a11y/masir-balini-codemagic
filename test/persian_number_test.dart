import 'package:flutter_test/flutter_test.dart';
import 'package:masir_balini/core/persian.dart';

void main() {
  group('parseLocalizedInt', () {
    test('parses ASCII digits', () {
      expect(parseLocalizedInt('123'), 123);
    });

    test('parses Persian digits', () {
      expect(parseLocalizedInt('۱۲۳'), 123);
    });

    test('parses Arabic-Indic digits', () {
      expect(parseLocalizedInt('١٢٣'), 123);
    });

    test('rejects non-numeric text', () {
      expect(parseLocalizedInt('۱۲a'), isNull);
    });
  });
}
