"""مولّد تلقائياً — مكتبة ccfraud_detector لـ APL.

مكتبة ccfraud_detector للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ccfraud_detector، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CCFRAUD_DETECTOR_FUNCS = {
    "كفراود_ديتيكتور_ديتيكتور_CC_فراود_ديتيكتور": "ccfraud_detector.detector.CCFraudDetector",
    "كفراود_ديتيكتور_ديتيكتور_CC_فراود_ديتيكتور_اناليز_بيرسون_يماج": "ccfraud_detector.detector.CCFraudDetector.analyze_person_image",
    "كفراود_ديتيكتور_ديتيكتور_CC_فراود_ديتيكتور_اناليز_ترانساكتيون": "ccfraud_detector.detector.CCFraudDetector.analyze_transaction",
    "كفراود_ديتيكتور_ديتيكتور_CC_فراود_ديتيكتور_اناليز_فيلد_سيجنالس": "ccfraud_detector.detector.CCFraudDetector.analyze_field_signals",
    "كفراود_ديتيكتور_ديتيكتور_CC_فراود_ديتيكتور_اناليز_كارد_يماج": "ccfraud_detector.detector.CCFraudDetector.analyze_card_image",
    "كفراود_ديتيكتور_ديتيكتور_CC_فراود_ديتيكتور_ديتيكت_سكام": "ccfraud_detector.detector.CCFraudDetector.detect_scam",
    "كفراود_ديتيكتور_ديتيكتور_CC_فراود_ديتيكتور_فاليدات_كارد_رقم": "ccfraud_detector.detector.CCFraudDetector.validate_card_number",
    "كفراود_ديتيكتور_ديتيكتور_CC_فراود_ديتيكتور_فاليدات_كف": "ccfraud_detector.detector.CCFraudDetector.validate_cvv",
    "كفراود_ديتيكتور_ديتيكتور_CC_فراود_ديتيكتور_فول_اناليسيس": "ccfraud_detector.detector.CCFraudDetector.full_analysis",
    "كفراود_ديتيكتور_ديتيكتور_ترانساكتيون": "ccfraud_detector.detector.Transaction",
    "كفراود_ديتيكتور_ديتيكتور_فراود_نتيجة": "ccfraud_detector.detector.FraudResult",
    "كفراود_ديتيكتور_ديتيكتور_فراود_نتيجة_إلى_قاموس": "ccfraud_detector.detector.FraudResult.to_dict",
    "كفراود_ديتيكتور_ديتيكتور_فراود_نوع": "ccfraud_detector.detector.FraudType",
}

CCFRAUD_DETECTOR_CONSTS = {
    "كفراود_ديتيكتور_ديتيكتور_CC_فراود_ديتيكتور_FRAUD_ديتيكتيون_برومبت": "ccfraud_detector.detector.CCFraudDetector.FRAUD_DETECTION_PROMPT",
}

IMPORT_MODULES = ['ccfraud_detector', 'ccfraud_detector.detector']
IMPORT_CHECK = r"(?<![\w.])(?:ccfraud_detector)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CCFRAUD_DETECTOR_HELP = [
    "# ccfraud_detector - مكتبة ccfraud_detector للغة APL",
]

_CCFRAUD_DETECTOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ccfraud_detector_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CCFRAUD_DETECTOR_CONSTS:
        return CCFRAUD_DETECTOR_CONSTS[word]
    if word in CCFRAUD_DETECTOR_FUNCS:
        return CCFRAUD_DETECTOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CCFRAUD_DETECTOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CCFRAUD_DETECTOR_TOKEN.sub(_ccfraud_detector_replace, text)
