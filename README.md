Last updated: 2026-12-08

# مكتبة pypkgsize للغة APL

مكتبة pkgsize للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pkgsize`.

## التثبيت

```
عمار مكتبة تحميل pypkgsize
```

أو من داخل مشروعك:

```apl
استورد pkgsize
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pkgsize`، فلازم تكون متسطبة:

```
pip install pypkgsize
```

## الكلمات اللي بتضيفها

**6 عنصراً عربياً** (الدوال: 6، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بكجسيز_كلي_بارس_حجم_إلى_بايتات` | `pkgsize.cli.parse_size_to_bytes` | دالة |
| `بكجسيز_كلي_برينت_فيرسيون` | `pkgsize.cli.print_version` | دالة |
| `بكجسيز_كلي_فورمات_حجم` | `pkgsize.cli.format_size` | دالة |
| `بكجسيز_كلي_هل_فاليد_فينف` | `pkgsize.cli.is_valid_venv` | دالة |
| `بكجسيز_كور_جلب_باكاج_حجم` | `pkgsize.core.get_package_size` | دالة |
| `بكجسيز_كور_جلب_ينستاليد_باكاجيس_معلومات` | `pkgsize.core.get_installed_packages_info` | دالة |
