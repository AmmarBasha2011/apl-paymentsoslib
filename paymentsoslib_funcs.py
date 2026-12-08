"""مولّد تلقائياً — مكتبة paymentsoslib لـ APL.

مكتبة paymentsoslib للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية paymentsoslib، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PAYMENTSOSLIB_FUNCS = {
    "بيمينتسوسليب_بيمينتسوس_بيمينتس_OS": "paymentsoslib.paymentsos.PaymentsOS",
    "بيمينتسوسليب_بيمينتسوس_بيمينتس_OS_إنشاء_ريبورت_ريكويست": "paymentsoslib.paymentsos.PaymentsOS.create_report_request",
    "بيمينتسوسليب_بيمينتسوس_بيمينتس_OS_إنشاء_سيسيون": "paymentsoslib.paymentsos.PaymentsOS.create_session",
    "بيمينتسوسليب_بيمينتسوس_بيمينتس_OS_خطأ": "paymentsoslib.paymentsos.PaymentsOSError",
    "بيمينتسوسليب_بيمينتسوس_بيمينتس_OS_دونلود_ريبورت_إلى_كسف": "paymentsoslib.paymentsos.PaymentsOS.download_report_to_csv",
    "بيمينتسوسليب_بيمينتسوس_بيمينتس_OS_ريتريف_ريبورت_ريكويست": "paymentsoslib.paymentsos.PaymentsOS.retrieve_report_request",
}

PAYMENTSOSLIB_CONSTS = {
}

IMPORT_MODULES = ['paymentsoslib', 'paymentsoslib.paymentsos']
IMPORT_CHECK = r"(?<![\w.])(?:paymentsoslib)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PAYMENTSOSLIB_HELP = [
    "# paymentsoslib - مكتبة paymentsoslib للغة APL",
]

_PAYMENTSOSLIB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _paymentsoslib_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PAYMENTSOSLIB_CONSTS:
        return PAYMENTSOSLIB_CONSTS[word]
    if word in PAYMENTSOSLIB_FUNCS:
        return PAYMENTSOSLIB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PAYMENTSOSLIB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PAYMENTSOSLIB_TOKEN.sub(_paymentsoslib_replace, text)
