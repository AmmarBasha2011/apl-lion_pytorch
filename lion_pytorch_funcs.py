"""مولّد تلقائياً — مكتبة lion_pytorch لـ APL.

مكتبة lion_pytorch للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية lion_pytorch، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LION_PYTORCH_FUNCS = {
    "ليون_بيتورتش_تريتون_حدّث_فن": "lion_pytorch.triton.update_fn",
    "ليون_بيتورتش_فوريتش_ليون": "lion_pytorch.foreach.Lion",
    "ليون_بيتورتش_فوريتش_ليون_ستيب": "lion_pytorch.foreach.Lion.step",
    "ليون_بيتورتش_فوريتش_يكسيستس": "lion_pytorch.foreach.exists",
    "ليون_بيتورتش_كاوتياوس_ليون_ليون": "lion_pytorch.cautious_lion.Lion",
    "ليون_بيتورتش_كاوتياوس_ليون_ليون_ستيب": "lion_pytorch.cautious_lion.Lion.step",
    "ليون_بيتورتش_كاوتياوس_ليون_يكسيستس": "lion_pytorch.cautious_lion.exists",
    "ليون_بيتورتش_ليون_بيتورتش_حدّث_فن": "lion_pytorch.lion_pytorch.update_fn",
    "ليون_بيتورتش_ليون_بيتورتش_ليون": "lion_pytorch.lion_pytorch.Lion",
    "ليون_بيتورتش_ليون_بيتورتش_ليون_ستيب": "lion_pytorch.lion_pytorch.Lion.step",
    "ليون_بيتورتش_ليون_بيتورتش_يكسيستس": "lion_pytorch.lion_pytorch.exists",
}

LION_PYTORCH_CONSTS = {
}

IMPORT_MODULES = ['lion_pytorch', 'lion_pytorch.cautious_lion', 'lion_pytorch.foreach', 'lion_pytorch.lion_pytorch', 'lion_pytorch.triton']
IMPORT_CHECK = r"(?<![\w.])(?:lion_pytorch)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LION_PYTORCH_HELP = [
    "# lion_pytorch - مكتبة lion_pytorch للغة APL",
]

_LION_PYTORCH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _lion_pytorch_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LION_PYTORCH_CONSTS:
        return LION_PYTORCH_CONSTS[word]
    if word in LION_PYTORCH_FUNCS:
        return LION_PYTORCH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LION_PYTORCH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LION_PYTORCH_TOKEN.sub(_lion_pytorch_replace, text)
