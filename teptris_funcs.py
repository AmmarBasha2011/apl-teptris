"""مولّد تلقائياً — مكتبة teptris لـ APL.

مكتبة teptris للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية teptris، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TEPTRIS_FUNCS = {
    "تيبتريس_TOML_ديكود_خطأ": "teptris.TOMLDecodeError",
    "تيبتريس_بلان_بلان": "teptris.plan.Plan",
    "تيبتريس_بلان_بلان_بويلد": "teptris.plan.plan_build",
    "تيبتريس_بلان_بلان_والك": "teptris.plan.plan_walk",
    "تيبتريس_حمّل": "teptris.load",
    "تيبتريس_دومبس": "teptris.dumps",
    "تيبتريس_دومبس_دوك": "teptris.dumps_doc",
    "تيبتريس_ديسكريبتور_ديسكريبتور": "teptris.descriptor.Descriptor",
    "تيبتريس_ديسكريبتور_ديسكريبتور_بويلد": "teptris.descriptor.Descriptor.build",
    "تيبتريس_ديسكريبتور_ديسكريبتور_والك": "teptris.descriptor.Descriptor.walk",
    "تيبتريس_ستشيما": "teptris.Schema",
    "تيبتريس_ستشيما_فاليد": "teptris.Schema.valid",
    "تيبتريس_ستشيما_فاليدات": "teptris.Schema.validate",
    "تيبتريس_كومبيل_ستشيما": "teptris.compile_schema",
    "تيبتريس_لودس": "teptris.loads",
    "تيبتريس_لودس_باتش": "teptris.loads_batch",
    "تيبتريس_لودس_دوك": "teptris.loads_doc",
    "تيبتريس_لودس_كسول": "teptris.loads_lazy",
    "تيبتريس_لودس_كسول_باتش": "teptris.loads_lazy_batch",
    "تيبتريس_يديت": "teptris.edit",
    "تيبتريس_ينجين_فيرسيون": "teptris.engine_version",
}

TEPTRIS_CONSTS = {
}

IMPORT_MODULES = ['teptris', 'teptris.descriptor', 'teptris.plan']
IMPORT_CHECK = r"(?<![\w.])(?:teptris)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TEPTRIS_HELP = [
    "# teptris - مكتبة teptris للغة APL",
]

_TEPTRIS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _teptris_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TEPTRIS_CONSTS:
        return TEPTRIS_CONSTS[word]
    if word in TEPTRIS_FUNCS:
        return TEPTRIS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TEPTRIS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TEPTRIS_TOKEN.sub(_teptris_replace, text)
