"""مولّد تلقائياً — مكتبة iterators لـ APL.

مكتبة iterators للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية iterators، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ITERATORS_FUNCS = {
    "يتيراتورس_مكرر_بيب_اسينك_مكرر_بيب": "iterators.iterator_pipe.AsyncIteratorPipe",
    "يتيراتورس_مكرر_بيب_اسينك_مكرر_بيب_أغلق": "iterators.iterator_pipe.AsyncIteratorPipe.close",
    "يتيراتورس_مكرر_بيب_اسينك_مكرر_بيب_بوت": "iterators.iterator_pipe.AsyncIteratorPipe.put",
    "يتيراتورس_مكرر_بيب_مكرر_بيب": "iterators.iterator_pipe.IteratorPipe",
    "يتيراتورس_مكرر_بيب_مكرر_بيب_أغلق": "iterators.iterator_pipe.IteratorPipe.close",
    "يتيراتورس_مكرر_بيب_مكرر_بيب_بوت": "iterators.iterator_pipe.IteratorPipe.put",
    "يتيراتورس_مهلة_مكرر_اسينك_مهلة_مكرر": "iterators.timeout_iterator.AsyncTimeoutIterator",
    "يتيراتورس_مهلة_مكرر_اسينك_مهلة_مكرر_جلب_سينتينيل": "iterators.timeout_iterator.AsyncTimeoutIterator.get_sentinel",
    "يتيراتورس_مهلة_مكرر_اسينك_مهلة_مكرر_ضبط_ريسيت_عند_التالي": "iterators.timeout_iterator.AsyncTimeoutIterator.set_reset_on_next",
    "يتيراتورس_مهلة_مكرر_اسينك_مهلة_مكرر_ضبط_مهلة": "iterators.timeout_iterator.AsyncTimeoutIterator.set_timeout",
    "يتيراتورس_مهلة_مكرر_اسينك_مهلة_مكرر_ينتيروبت": "iterators.timeout_iterator.AsyncTimeoutIterator.interrupt",
    "يتيراتورس_مهلة_مكرر_مهلة_مكرر": "iterators.timeout_iterator.TimeoutIterator",
    "يتيراتورس_مهلة_مكرر_مهلة_مكرر_جلب_سينتينيل": "iterators.timeout_iterator.TimeoutIterator.get_sentinel",
    "يتيراتورس_مهلة_مكرر_مهلة_مكرر_ضبط_ريسيت_عند_التالي": "iterators.timeout_iterator.TimeoutIterator.set_reset_on_next",
    "يتيراتورس_مهلة_مكرر_مهلة_مكرر_ضبط_مهلة": "iterators.timeout_iterator.TimeoutIterator.set_timeout",
    "يتيراتورس_مهلة_مكرر_مهلة_مكرر_ينتيروبت": "iterators.timeout_iterator.TimeoutIterator.interrupt",
}

ITERATORS_CONSTS = {
    "يتيراتورس_مهلة_مكرر_اسينك_مهلة_مكرر_ZERO_مهلة": "iterators.timeout_iterator.AsyncTimeoutIterator.ZERO_TIMEOUT",
    "يتيراتورس_مهلة_مكرر_مهلة_مكرر_ZERO_مهلة": "iterators.timeout_iterator.TimeoutIterator.ZERO_TIMEOUT",
}

IMPORT_MODULES = ['iterators', 'iterators.iterator_pipe', 'iterators.timeout_iterator']
IMPORT_CHECK = r"(?<![\w.])(?:iterators)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ITERATORS_HELP = [
    "# iterators - مكتبة iterators للغة APL",
]

_ITERATORS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _iterators_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ITERATORS_CONSTS:
        return ITERATORS_CONSTS[word]
    if word in ITERATORS_FUNCS:
        return ITERATORS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ITERATORS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ITERATORS_TOKEN.sub(_iterators_replace, text)
