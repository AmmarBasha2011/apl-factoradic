"""مولّد تلقائياً — مكتبة factoradic لـ APL.

مكتبة factoradic للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية factoradic، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FACTORADIC_FUNCS = {
    "فاكتوراديك_كلي_اعكس_ينوميرات": "factoradic.cli.reverse_enumerate",
    "فاكتوراديك_كلي_فروم_كويفيسينتس": "factoradic.cli.from_coefficients",
    "فاكتوراديك_كلي_فروم_ينتيجير": "factoradic.cli.from_integer",
    "فاكتوراديك_كلي_مين": "factoradic.cli.main",
    "فاكتوراديك_كونفيرت_إلى_فاكتوراديك": "factoradic.convert.to_factoradic",
    "فاكتوراديك_كونفيرت_فروم_فاكتوراديك": "factoradic.convert.from_factoradic",
}

FACTORADIC_CONSTS = {
}

IMPORT_MODULES = ['factoradic', 'factoradic.cli', 'factoradic.convert']
IMPORT_CHECK = r"(?<![\w.])(?:factoradic)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FACTORADIC_HELP = [
    "# factoradic - مكتبة factoradic للغة APL",
]

_FACTORADIC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _factoradic_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FACTORADIC_CONSTS:
        return FACTORADIC_CONSTS[word]
    if word in FACTORADIC_FUNCS:
        return FACTORADIC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FACTORADIC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FACTORADIC_TOKEN.sub(_factoradic_replace, text)
