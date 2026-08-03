# محتویات بسته اصلاح‌شده

## ساخت و CI

- `.github/workflows/main.yml` — تحلیل، تست و ساخت Release APK
- `tool/prepare_android.sh` — تولید امن Android در Linux/GitHub
- `tool/prepare_android.bat` — تولید امن Android در Windows
- `tool/validate_project.py` — اعتبارسنج مستقل داده و assetها
- `bootstrap.sh` — ساخت کامل در Linux/macOS
- `01_PREPARE_PROJECT.bat` تا `04_CLEAN_AND_RETRY.bat` — گردش‌کار Windows

## سورس و تست

- `lib/` — کد Flutter، دیتابیس، خدمات و رابط کاربری
- `test/` — تست محاسبات گزارش، مرور تطبیقی، داده اولیه و ارقام فارسی
- `pubspec.yaml` — نسخه‌ها و تنظیمات پروژه
- `analysis_options.yaml` — قواعد تحلیل کد

## داده، طراحی و نمونه پشتیبان

- `assets/seed/clinical_psychology_plan_1405_professional_final.xlsx`
- `assets/seed/normalized_seed_v2.json`
- `assets/branding/` — آیکون‌های برنامه
- `assets/ui/` — تصاویر مرجع رابط
- `samples/initial_program.masirbackup` — دیتابیس نمونه سالم

## راهنما و گزارش

- `START_HERE_FA.txt`
- `GITHUB_APK_FA.md`
- `README_FA.md`
- `SETUP_WINDOWS_FA.md`
- `FIX_REPORT_FA.md`
- `VALIDATION_REPORT.md`
- `PROJECT_STATUS.md`
- `PRODUCT_SPEC_FA.md`
- `UI_DESIGN_SPEC_FA.md`
- `MASTER_BUILD_PROMPT_EN.md`
- `CHANGELOG.md`
