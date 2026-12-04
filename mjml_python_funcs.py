"""مولّد تلقائياً — مكتبة mjml_python لـ APL.

مكتبة mjml للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mjml، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MJML_PYTHON_FUNCS = {
    "مجمل_مجمل": "mjml.Mjml",
    "مجمل_مجمل_بارس": "mjml.mjml.parse",
    "مجمل_مجمل_خطأ": "mjml.MjmlError",
    "مجمل_مجمل_ريندير": "mjml.Mjml.render",
    "مجمل_مجمل_مجمل_2_هتمل": "mjml.mjml.mjml2html",
    "مجمل_مجمل_وارنينج": "mjml.MjmlWarning",
}

MJML_PYTHON_CONSTS = {
}

IMPORT_MODULES = ['mjml', 'mjml.mjml']
IMPORT_CHECK = r"(?<![\w.])(?:mjml)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MJML_PYTHON_HELP = [
    "# mjml_python - مكتبة mjml للغة APL",
]

_MJML_PYTHON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mjml_python_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MJML_PYTHON_CONSTS:
        return MJML_PYTHON_CONSTS[word]
    if word in MJML_PYTHON_FUNCS:
        return MJML_PYTHON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MJML_PYTHON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MJML_PYTHON_TOKEN.sub(_mjml_python_replace, text)
