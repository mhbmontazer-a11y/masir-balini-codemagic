# مسیر بالینی

اپلیکیشن فارسی آفلاین برای اجرای برنامه جامع کارشناسی ارشد روان‌شناسی بالینی.

## سریع‌ترین روش ساخت APK با GitHub

راهنمای کامل در فایل زیر است:

```text
GITHUB_APK_FA.md
```

پس از Push پروژه، workflow با نام `Build Flutter APK` به‌صورت خودکار اعتبارسنجی، تحلیل، تست و ساخت APK را انجام می‌دهد. خروجی از بخش **Actions > Artifacts** دریافت می‌شود.

## ساخت روی Windows

فایل‌ها را به‌ترتیب اجرا کنید:

1. `01_PREPARE_PROJECT.bat`
2. `02_RUN_ON_PHONE.bat`
3. `03_BUILD_APK.bat`

اسکریپت آماده‌سازی، پوشه Android را با نام معتبر می‌سازد؛ نام پوشه پروژه یا Repository روی نام پکیج Flutter اثر ندارد.

## معماری

- Flutter / Dart
- SQLite با `sqflite`
- رابط فارسی و RTL
- نمودار با `fl_chart`
- خروجی Excel با `excel`
- انتخاب و ذخیره فایل با `file_picker`
- تاریخ شمسی با `shamsi_date`

## داده‌ها

```text
assets/seed/clinical_psychology_plan_1405_professional_final.xlsx
assets/seed/normalized_seed_v2.json
```

در اولین اجرا، داده‌ها وارد SQLite می‌شوند و پس از آن SQLite منبع اصلی برنامه است.

## اعتبارسنجی محلی

```bash
python3 tool/validate_project.py
bash tool/prepare_android.sh
flutter pub get
dart run flutter_launcher_icons
flutter analyze
flutter test
flutter build apk --release
```

خروجی APK:

```text
build/app/outputs/flutter-apk/app-release.apk
```

جزئیات همه اصلاحات در `FIX_REPORT_FA.md` ثبت شده است.
