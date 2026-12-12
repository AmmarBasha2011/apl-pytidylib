"""مولّد تلقائياً — مكتبة pytidylib لـ APL.

مكتبة pytidylib للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tidylib، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTIDYLIB_FUNCS = {
    "تيديليب_تيدي_بيرسيستينت_تيدي": "tidylib.tidy.PersistentTidy",
    "تيديليب_تيدي_تيدي": "tidylib.tidy.Tidy",
    "تيديليب_تيدي_تيدي_تيدي_دوكومينت": "tidylib.tidy.Tidy.tidy_document",
    "تيديليب_تيدي_تيدي_تيدي_فراجمينت": "tidylib.tidy.Tidy.tidy_fragment",
    "تيديليب_تيدي_تيدي_دوكومينت": "tidylib.tidy.tidy_document",
    "تيديليب_تيدي_تيدي_فراجمينت": "tidylib.tidy.tidy_fragment",
    "تيديليب_تيدي_جلب_مودول_تيدي": "tidylib.tidy.get_module_tidy",
    "تيديليب_تيدي_ريليس_تيدي_دوك": "tidylib.tidy.release_tidy_doc",
    "تيديليب_تيدي_هل_ونيكود": "tidylib.tidy.is_unicode",
    "تيديليب_تيدي_ينكود_مفتاح_قيمة": "tidylib.tidy.encode_key_value",
    "تيديليب_سينك_إنشاء_سينك": "tidylib.sink.create_sink",
    "تيديليب_سينك_تيدي_اوتبوت_سينك": "tidylib.sink.TidyOutputSink",
    "تيديليب_سينك_ديستروي_سينك": "tidylib.sink.destroy_sink",
    "تيديليب_سينك_سينك": "tidylib.sink.Sink",
}

PYTIDYLIB_CONSTS = {
    "تيديليب_تيدي_KEEP_DOC_وارنينج": "tidylib.tidy.KEEP_DOC_WARNING",
    "تيديليب_تيدي_ينوميم": "tidylib.tidy.ENOMEM",
}

IMPORT_MODULES = ['tidylib', 'tidylib.sink', 'tidylib.tidy']
IMPORT_CHECK = r"(?<![\w.])(?:tidylib)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTIDYLIB_HELP = [
    "# pytidylib - مكتبة pytidylib للغة APL",
]

_PYTIDYLIB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytidylib_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTIDYLIB_CONSTS:
        return PYTIDYLIB_CONSTS[word]
    if word in PYTIDYLIB_FUNCS:
        return PYTIDYLIB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTIDYLIB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTIDYLIB_TOKEN.sub(_pytidylib_replace, text)
