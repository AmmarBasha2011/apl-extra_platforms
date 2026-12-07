# مكتبة extra_platforms للغة APL

مكتبة extra_platforms للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `extra_platforms`.

## التثبيت

```
عمار مكتبة تحميل extra_platforms
```

أو من داخل مشروعك:

```apl
استورد extra_platforms
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `extra_platforms`، فلازم تكون متسطبة:

```
pip install extra-platforms
```

## الكلمات اللي بتضيفها

**52 عنصراً عربياً** (الدوال: 47، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يكسترا_بلاتفورمس_بلاتفورم_معلومات_جلب_ماكوس_كودينام` | `extra_platforms.platform_info.get_macos_codename` | دالة |
| `يكسترا_بلاتفورمس_بلاتفورم_معلومات_ماكوس_معلومات` | `extra_platforms.platform_info.macos_info` | دالة |
| `يكسترا_بلاتفورمس_بلاتفورم_معلومات_نوافذ_معلومات` | `extra_platforms.platform_info.windows_info` | دالة |
| `يكسترا_بلاتفورمس_بلاتفورم_معلومات_ويبوس_معلومات` | `extra_platforms.platform_info.webos_info` | دالة |
| `يكسترا_بلاتفورمس_بلاتفورم_معلومات_ينفاليدات_وس_ريليس_ذاكرة_مؤقتة` | `extra_platforms.platform_info.invalidate_os_release_cache` | دالة |
| `يكسترا_بلاتفورمس_بيتيست_اكتب_فاك_يكسيكوتابل` | `extra_platforms.pytest.write_fake_executable` | دالة |
| `يكسترا_بلاتفورمس_تريت_CI` | `extra_platforms.trait.CI` | دالة |
| `يكسترا_بلاتفورمس_تريت_اجينت` | `extra_platforms.trait.Agent` | دالة |
| `يكسترا_بلاتفورمس_تريت_ارتشيتيكتور` | `extra_platforms.trait.Architecture` | دالة |
| `يكسترا_بلاتفورمس_تريت_ارتشيتيكتور_معلومات` | `extra_platforms.trait.Architecture.info` | دالة |
| `يكسترا_بلاتفورمس_تريت_بلاتفورم` | `extra_platforms.trait.Platform` | دالة |
| `يكسترا_بلاتفورمس_تريت_بلاتفورم_معلومات` | `extra_platforms.trait.Platform.info` | دالة |
| `يكسترا_بلاتفورمس_تريت_تريت` | `extra_platforms.trait.Trait` | دالة |
| `يكسترا_بلاتفورمس_تريت_تريت_جراوبس` | `extra_platforms.trait.Trait.groups` | دالة |
| `يكسترا_بلاتفورمس_تريت_تريت_معلومات` | `extra_platforms.trait.Trait.info` | دالة |
| `يكسترا_بلاتفورمس_تريت_تيرمينال` | `extra_platforms.trait.Terminal` | دالة |
| `يكسترا_بلاتفورمس_تريت_تيرمينال_معلومات` | `extra_platforms.trait.Terminal.info` | دالة |
| `يكسترا_بلاتفورمس_تريت_شيل` | `extra_platforms.trait.Shell` | دالة |
| `يكسترا_بلاتفورمس_تريت_شيل_معلومات` | `extra_platforms.trait.Shell.info` | دالة |
| `يكسترا_بلاتفورمس_تريت_شيل_يكسيكوتابل_ناميس` | `extra_platforms.trait.Shell.executable_names` | دالة |
| `يكسترا_بلاتفورمس_جمّع_تريتس_فروم_يدس` | `extra_platforms.group.traits_from_ids` | دالة |
| `يكسترا_بلاتفورمس_جمّع_جراوبس_فروم_يدس` | `extra_platforms.group.groups_from_ids` | دالة |
| `يكسترا_بلاتفورمس_جمّع_جمّع` | `extra_platforms.group.Group` | دالة |
| `يكسترا_بلاتفورمس_جمّع_جمّع_أضف` | `extra_platforms.group.Group.add` | دالة |
| `يكسترا_بلاتفورمس_جمّع_جمّع_اتحاد` | `extra_platforms.group.Group.union` | دالة |
| `يكسترا_بلاتفورمس_جمّع_جمّع_احذف` | `extra_platforms.group.Group.remove` | دالة |
| `يكسترا_بلاتفورمس_جمّع_جمّع_اسحب` | `extra_platforms.group.Group.pop` | دالة |
| `يكسترا_بلاتفورمس_جمّع_جمّع_امسح` | `extra_platforms.group.Group.clear` | دالة |
| `يكسترا_بلاتفورمس_جمّع_جمّع_انسخ` | `extra_platforms.group.Group.copy` | دالة |
| `يكسترا_بلاتفورمس_جمّع_جمّع_تجاهل` | `extra_platforms.group.Group.discard` | دالة |
| `يكسترا_بلاتفورمس_جمّع_جمّع_تقاطع` | `extra_platforms.group.Group.intersection` | دالة |
| `يكسترا_بلاتفورمس_جمّع_جمّع_جزئية` | `extra_platforms.group.Group.issubset` | دالة |
| `يكسترا_بلاتفورمس_جمّع_جمّع_ديتيكتيون_فونك_يد` | `extra_platforms.group.Group.detection_func_id` | دالة |
| `يكسترا_بلاتفورمس_جمّع_جمّع_سكيب_مزخرف_يد` | `extra_platforms.group.Group.skip_decorator_id` | دالة |
| `يكسترا_بلاتفورمس_جمّع_جمّع_شاملة` | `extra_platforms.group.Group.issuperset` | دالة |
| `يكسترا_بلاتفورمس_جمّع_جمّع_عناصر` | `extra_platforms.group.Group.items` | دالة |
| `يكسترا_بلاتفورمس_جمّع_جمّع_فرق` | `extra_platforms.group.Group.difference` | دالة |
| `يكسترا_بلاتفورمس_جمّع_جمّع_فولينتيرسيكتس` | `extra_platforms.group.Group.fullyintersects` | دالة |
| `يكسترا_بلاتفورمس_جمّع_جمّع_كانونيكال` | `extra_platforms.group.Group.canonical` | دالة |
| `يكسترا_بلاتفورمس_جمّع_جمّع_متماثل_فرق` | `extra_platforms.group.Group.symmetric_difference` | دالة |
| `يكسترا_بلاتفورمس_جمّع_جمّع_ميمبير_يدس` | `extra_platforms.group.Group.member_ids` | دالة |
| `يكسترا_بلاتفورمس_جمّع_جمّع_ونليس_مزخرف_يد` | `extra_platforms.group.Group.unless_decorator_id` | دالة |
| `يكسترا_بلاتفورمس_جمّع_جمّع_يسديسجوينت` | `extra_platforms.group.Group.isdisjoint` | دالة |
| `يكسترا_بلاتفورمس_جمّع_ريدوك` | `extra_platforms.group.reduce` | دالة |
| `يكسترا_بلاتفورمس_جمّع_يكستراكت_ميمبيرس` | `extra_platforms.group.extract_members` | دالة |
| `يكسترا_بلاتفورمس_ديتيكتيون_شيل_فروم_مسار` | `extra_platforms.detection.shell_from_path` | دالة |
| `يكسترا_بلاتفورمس_ديتيكتيون_ينفاليدات_كاتشيس` | `extra_platforms.detection.invalidate_caches` | دالة |
| `يكسترا_بلاتفورمس_بلاتفورم_معلومات_TYPE_تشيكينج` | `extra_platforms.platform_info.TYPE_CHECKING` | ثابت |
| `يكسترا_بلاتفورمس_بيتيست_TYPE_تشيكينج` | `extra_platforms.pytest.TYPE_CHECKING` | ثابت |
| `يكسترا_بلاتفورمس_تريت_TYPE_تشيكينج` | `extra_platforms.trait.TYPE_CHECKING` | ثابت |
| `يكسترا_بلاتفورمس_جمّع_TYPE_تشيكينج` | `extra_platforms.group.TYPE_CHECKING` | ثابت |
| `يكسترا_بلاتفورمس_ديتيكتيون_TYPE_تشيكينج` | `extra_platforms.detection.TYPE_CHECKING` | ثابت |
