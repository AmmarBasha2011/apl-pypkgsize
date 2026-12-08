"""مولّد تلقائياً — مكتبة pypkgsize لـ APL.

مكتبة pkgsize للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pkgsize، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYPKGSIZE_FUNCS = {
    "بكجسيز_كلي_بارس_حجم_إلى_بايتات": "pkgsize.cli.parse_size_to_bytes",
    "بكجسيز_كلي_برينت_فيرسيون": "pkgsize.cli.print_version",
    "بكجسيز_كلي_فورمات_حجم": "pkgsize.cli.format_size",
    "بكجسيز_كلي_هل_فاليد_فينف": "pkgsize.cli.is_valid_venv",
    "بكجسيز_كور_جلب_باكاج_حجم": "pkgsize.core.get_package_size",
    "بكجسيز_كور_جلب_ينستاليد_باكاجيس_معلومات": "pkgsize.core.get_installed_packages_info",
}

PYPKGSIZE_CONSTS = {
}

IMPORT_MODULES = ['pkgsize', 'pkgsize.cli', 'pkgsize.core']
IMPORT_CHECK = r"(?<![\w.])(?:pkgsize)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYPKGSIZE_HELP = [
    "# pypkgsize - مكتبة pkgsize للغة APL",
]

_PYPKGSIZE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pypkgsize_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYPKGSIZE_CONSTS:
        return PYPKGSIZE_CONSTS[word]
    if word in PYPKGSIZE_FUNCS:
        return PYPKGSIZE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYPKGSIZE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYPKGSIZE_TOKEN.sub(_pypkgsize_replace, text)
