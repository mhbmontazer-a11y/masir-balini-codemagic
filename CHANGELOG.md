# تغییرات

## 1.0.3+4

- افزودن workflow اختصاصی Codemagic در فایل `codemagic.yaml`.
- ساخت خودکار پلتفرم Android بدون بازنویسی سورس.
- اجرای اعتبارسنجی، تحلیل، تست و ساخت APK در Codemagic.
- خروجی APK و فایل SHA-256 به‌عنوان Artifact.

# تغییرات نسخه‌ها

## 1.0.2+3

- ساختار کامل Flutter در پوشه‌های `lib/`، `assets/`، `test/` و `tool/` تثبیت شد.
- Workflow اصلی به `.github/workflows/main.yml` منتقل شد و فایل Workflow تکراری حذف شد.
- دستور خطرناک `flutter create .` حذف شد تا کد برنامه با قالب پیش‌فرض Flutter بازنویسی نشود.
- ساخت Android فقط در پوشه موقت انجام می‌شود و صرفاً پوشه `android/` به پروژه منتقل می‌شود.
- اسکریپت `github_prepare.py` برای ترمیم خودکار آپلود تخت‌شده و کنترل فایل‌های ضروری اضافه شد.
- خطاهای Dot Shorthand مربوط به قالب پیش‌فرض Flutter با جلوگیری از بازنویسی `lib/main.dart` رفع شد.
- مراحل اعتبارسنجی داده‌ها، `flutter analyze`، تست‌ها و بررسی فایل APK در CI اجباری شدند.

# Changelog

## 1.0.1+2

- Rebuilt GitHub Actions pipeline for deterministic Android project generation.
- Added data/package validation before build.
- Added analyze, tests, APK verification, checksum, and artifact safeguards.
- Migrated deprecated radio selection APIs to `RadioGroup`.
- Hardened SQLite backup validation and rollback behavior.
- Migrated file operations to the static API required by `file_picker` 11.
- Fixed canceled Excel exports being recorded as successful.
- Added input validation, localized Persian/Arabic number parsing, and timer lifecycle improvements.
- Disposed temporary form controllers after modal dismissal.
- Updated build and Windows helper scripts.
