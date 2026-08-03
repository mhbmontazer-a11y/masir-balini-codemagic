# گزارش اعتبارسنجی بسته سورس — نسخه ۱٫۰٫۱

## داده اولیه

- روزهای برنامه: ۸۱
- هفته‌ها: ۱۲
- واحدهای مطالعه: ۱۸۰
- درس‌ها: ۳
- شناسه‌های واحد: U001 تا U180، بدون تکرار
- دقیقه برنامه: ۱۹٬۴۴۰
- صفحات برنامه: ۲٬۰۷۵
- تست‌های برنامه: ۱٬۳۷۷

## بررسی‌های انجام‌شده در این محیط

- اعتبار و شمارش رکوردهای JSON
- تطابق SHA-256 فایل Excel با مقدار ثبت‌شده در JSON
- سلامت ZIP داخلی فایل XLSX و نام Sheetها
- امضای PNG و ابعاد تصاویر و آیکون ۱۰۲۴×۱۰۲۴
- `PRAGMA integrity_check` دیتابیس نمونه و شمارش جدول‌های اصلی
- وجود همه assetهای تعریف‌شده در `pubspec.yaml`
- Parse شدن فایل‌های YAML
- کنترل نحوی اسکریپت‌های Bash با `bash -n`
- اجرای آزمایشی `tool/prepare_android.sh` با Flutter شبیه‌سازی‌شده
- کنترل واژگانی همه فایل‌های Dart، رشته‌ها، کامنت‌ها و تعادل delimiterها
- کنترل نبود API قدیمی `RadioListTile.groupValue/onChanged`
- کنترل نبود وابستگی استفاده‌نشده `path_provider`

## کنترل‌های اجباری GitHub Actions

workflow فقط پس از موفقیت همه مراحل زیر APK تحویل می‌دهد:

1. نصب Flutter 3.44.8 و Java 17
2. تولید امن پوشه Android با نام پروژه معتبر
3. اجرای `tool/validate_project.py`
4. `flutter pub get`
5. تولید launcher icon
6. `flutter analyze`
7. `flutter test`
8. `flutter build apk --release`
9. کنترل وجود APK و ساخت SHA-256

## محدودیت صادقانه اعتبارسنجی محلی

Flutter SDK و Android SDK در محیط اصلاح پروژه نصب نبودند؛ بنابراین اجرای واقعی `flutter analyze`، `flutter test` و Gradle/APK در همین محیط ممکن نشد. این مراحل در GitHub Actions اجباری‌اند و workflow در صورت شکست هرکدام Artifact تولید نمی‌کند.
