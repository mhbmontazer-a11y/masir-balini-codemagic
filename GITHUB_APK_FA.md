# ساخت APK با GitHub Actions

این نسخه برای ساخت APK بدون نیاز به قرار دادن پوشه `android/` در مخزن آماده شده است. پوشه Android در زمان اجرای GitHub Actions با یک نام پروژه معتبر ساخته می‌شود؛ بنابراین نام Repository می‌تواند دارای خط تیره باشد.

## بارگذاری صحیح در GitHub

1. فایل ZIP را استخراج کنید.
2. یک Repository جدید بسازید.
3. **محتویات داخل پوشه** را در ریشه Repository قرار دهید؛ فایل `pubspec.yaml` باید مستقیماً در صفحه اول Repository دیده شود.
4. مطمئن شوید مسیر `.github/workflows/main.yml` نیز بارگذاری شده است.
5. تغییرات را روی هر شاخه‌ای Push کنید.

## دریافت APK

1. وارد زبانه **Actions** شوید.
2. workflow با نام **Build Masir Balini APK** را باز کنید.
3. اجرای سبزرنگ را انتخاب کنید.
4. در بخش **Artifacts** فایل `masir-balini-apk-...` را دانلود کنید.
5. داخل Artifact این دو فایل وجود دارد:
   - `app-release.apk`
   - `app-release.apk.sha256`

workflow قبل از ساخت APK این مراحل را اجباری اجرا می‌کند:

- ساخت امن فایل‌های Android با نام `masir_balini`؛
- کنترل JSON، Excel، تصاویر و دیتابیس نمونه؛
- دریافت وابستگی‌ها؛
- تولید آیکون؛
- اجرای `flutter analyze`؛
- اجرای تست‌ها؛
- ساخت APK نسخه Release؛
- کنترل وجود و اندازه خروجی و تولید SHA-256.

## اجرای دستی workflow

در زبانه **Actions**، workflow را باز کرده و از **Run workflow** استفاده کنید. اجرای workflow با Push و Pull Request نیز خودکار است.

## مسیر خروجی در Runner

```text
build/app/outputs/flutter-apk/app-release.apk
```
