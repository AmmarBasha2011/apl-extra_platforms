"""مولّد تلقائياً — مكتبة extra_platforms لـ APL.

مكتبة extra_platforms للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية extra_platforms، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EXTRA_PLATFORMS_FUNCS = {
    "يكسترا_بلاتفورمس_بلاتفورم_معلومات_جلب_ماكوس_كودينام": "extra_platforms.platform_info.get_macos_codename",
    "يكسترا_بلاتفورمس_بلاتفورم_معلومات_ماكوس_معلومات": "extra_platforms.platform_info.macos_info",
    "يكسترا_بلاتفورمس_بلاتفورم_معلومات_نوافذ_معلومات": "extra_platforms.platform_info.windows_info",
    "يكسترا_بلاتفورمس_بلاتفورم_معلومات_ويبوس_معلومات": "extra_platforms.platform_info.webos_info",
    "يكسترا_بلاتفورمس_بلاتفورم_معلومات_ينفاليدات_وس_ريليس_ذاكرة_مؤقتة": "extra_platforms.platform_info.invalidate_os_release_cache",
    "يكسترا_بلاتفورمس_بيتيست_اكتب_فاك_يكسيكوتابل": "extra_platforms.pytest.write_fake_executable",
    "يكسترا_بلاتفورمس_تريت_CI": "extra_platforms.trait.CI",
    "يكسترا_بلاتفورمس_تريت_اجينت": "extra_platforms.trait.Agent",
    "يكسترا_بلاتفورمس_تريت_ارتشيتيكتور": "extra_platforms.trait.Architecture",
    "يكسترا_بلاتفورمس_تريت_ارتشيتيكتور_معلومات": "extra_platforms.trait.Architecture.info",
    "يكسترا_بلاتفورمس_تريت_بلاتفورم": "extra_platforms.trait.Platform",
    "يكسترا_بلاتفورمس_تريت_بلاتفورم_معلومات": "extra_platforms.trait.Platform.info",
    "يكسترا_بلاتفورمس_تريت_تريت": "extra_platforms.trait.Trait",
    "يكسترا_بلاتفورمس_تريت_تريت_جراوبس": "extra_platforms.trait.Trait.groups",
    "يكسترا_بلاتفورمس_تريت_تريت_معلومات": "extra_platforms.trait.Trait.info",
    "يكسترا_بلاتفورمس_تريت_تيرمينال": "extra_platforms.trait.Terminal",
    "يكسترا_بلاتفورمس_تريت_تيرمينال_معلومات": "extra_platforms.trait.Terminal.info",
    "يكسترا_بلاتفورمس_تريت_شيل": "extra_platforms.trait.Shell",
    "يكسترا_بلاتفورمس_تريت_شيل_معلومات": "extra_platforms.trait.Shell.info",
    "يكسترا_بلاتفورمس_تريت_شيل_يكسيكوتابل_ناميس": "extra_platforms.trait.Shell.executable_names",
    "يكسترا_بلاتفورمس_جمّع_تريتس_فروم_يدس": "extra_platforms.group.traits_from_ids",
    "يكسترا_بلاتفورمس_جمّع_جراوبس_فروم_يدس": "extra_platforms.group.groups_from_ids",
    "يكسترا_بلاتفورمس_جمّع_جمّع": "extra_platforms.group.Group",
    "يكسترا_بلاتفورمس_جمّع_جمّع_أضف": "extra_platforms.group.Group.add",
    "يكسترا_بلاتفورمس_جمّع_جمّع_اتحاد": "extra_platforms.group.Group.union",
    "يكسترا_بلاتفورمس_جمّع_جمّع_احذف": "extra_platforms.group.Group.remove",
    "يكسترا_بلاتفورمس_جمّع_جمّع_اسحب": "extra_platforms.group.Group.pop",
    "يكسترا_بلاتفورمس_جمّع_جمّع_امسح": "extra_platforms.group.Group.clear",
    "يكسترا_بلاتفورمس_جمّع_جمّع_انسخ": "extra_platforms.group.Group.copy",
    "يكسترا_بلاتفورمس_جمّع_جمّع_تجاهل": "extra_platforms.group.Group.discard",
    "يكسترا_بلاتفورمس_جمّع_جمّع_تقاطع": "extra_platforms.group.Group.intersection",
    "يكسترا_بلاتفورمس_جمّع_جمّع_جزئية": "extra_platforms.group.Group.issubset",
    "يكسترا_بلاتفورمس_جمّع_جمّع_ديتيكتيون_فونك_يد": "extra_platforms.group.Group.detection_func_id",
    "يكسترا_بلاتفورمس_جمّع_جمّع_سكيب_مزخرف_يد": "extra_platforms.group.Group.skip_decorator_id",
    "يكسترا_بلاتفورمس_جمّع_جمّع_شاملة": "extra_platforms.group.Group.issuperset",
    "يكسترا_بلاتفورمس_جمّع_جمّع_عناصر": "extra_platforms.group.Group.items",
    "يكسترا_بلاتفورمس_جمّع_جمّع_فرق": "extra_platforms.group.Group.difference",
    "يكسترا_بلاتفورمس_جمّع_جمّع_فولينتيرسيكتس": "extra_platforms.group.Group.fullyintersects",
    "يكسترا_بلاتفورمس_جمّع_جمّع_كانونيكال": "extra_platforms.group.Group.canonical",
    "يكسترا_بلاتفورمس_جمّع_جمّع_متماثل_فرق": "extra_platforms.group.Group.symmetric_difference",
    "يكسترا_بلاتفورمس_جمّع_جمّع_ميمبير_يدس": "extra_platforms.group.Group.member_ids",
    "يكسترا_بلاتفورمس_جمّع_جمّع_ونليس_مزخرف_يد": "extra_platforms.group.Group.unless_decorator_id",
    "يكسترا_بلاتفورمس_جمّع_جمّع_يسديسجوينت": "extra_platforms.group.Group.isdisjoint",
    "يكسترا_بلاتفورمس_جمّع_ريدوك": "extra_platforms.group.reduce",
    "يكسترا_بلاتفورمس_جمّع_يكستراكت_ميمبيرس": "extra_platforms.group.extract_members",
    "يكسترا_بلاتفورمس_ديتيكتيون_شيل_فروم_مسار": "extra_platforms.detection.shell_from_path",
    "يكسترا_بلاتفورمس_ديتيكتيون_ينفاليدات_كاتشيس": "extra_platforms.detection.invalidate_caches",
}

EXTRA_PLATFORMS_CONSTS = {
    "يكسترا_بلاتفورمس_بلاتفورم_معلومات_TYPE_تشيكينج": "extra_platforms.platform_info.TYPE_CHECKING",
    "يكسترا_بلاتفورمس_بيتيست_TYPE_تشيكينج": "extra_platforms.pytest.TYPE_CHECKING",
    "يكسترا_بلاتفورمس_تريت_TYPE_تشيكينج": "extra_platforms.trait.TYPE_CHECKING",
    "يكسترا_بلاتفورمس_جمّع_TYPE_تشيكينج": "extra_platforms.group.TYPE_CHECKING",
    "يكسترا_بلاتفورمس_ديتيكتيون_TYPE_تشيكينج": "extra_platforms.detection.TYPE_CHECKING",
}

IMPORT_MODULES = ['extra_platforms', 'extra_platforms.detection', 'extra_platforms.group', 'extra_platforms.platform_info', 'extra_platforms.pytest', 'extra_platforms.trait']
IMPORT_CHECK = r"(?<![\w.])(?:extra_platforms)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EXTRA_PLATFORMS_HELP = [
    "# extra_platforms - مكتبة extra_platforms للغة APL",
]

_EXTRA_PLATFORMS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _extra_platforms_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EXTRA_PLATFORMS_CONSTS:
        return EXTRA_PLATFORMS_CONSTS[word]
    if word in EXTRA_PLATFORMS_FUNCS:
        return EXTRA_PLATFORMS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EXTRA_PLATFORMS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EXTRA_PLATFORMS_TOKEN.sub(_extra_platforms_replace, text)
