"""مولّد تلقائياً — مكتبة awscurl لـ APL.

مكتبة awscurl للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية awscurl، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AWSCURL_FUNCS = {
    "اوسكورل_اوسكورل_احذف_افتراضي_بورت": "awscurl.awscurl.remove_default_port",
    "اوسكورل_اوسكورل_اوس_ورل_ينكود": "awscurl.awscurl.aws_url_encode",
    "اوسكورل_اوسكورل_بارس_بيانات": "awscurl.awscurl.parse_data",
    "اوسكورل_اوسكورل_بارس_هيدير": "awscurl.awscurl.parse_header",
    "اوسكورل_اوسكورل_تاسك_1_إنشاء_ا_كانونيكال_ريكويست": "awscurl.awscurl.task_1_create_a_canonical_request",
    "اوسكورل_اوسكورل_تاسك_2_إنشاء_ث_نص_إلى_سيجن": "awscurl.awscurl.task_2_create_the_string_to_sign",
    "اوسكورل_اوسكورل_تاسك_3_كالكولات_ث_سيجناتور": "awscurl.awscurl.task_3_calculate_the_signature",
    "اوسكورل_اوسكورل_تاسك_4_بويلد_اوث_هيديرس_فور_ث_ريكويست": "awscurl.awscurl.task_4_build_auth_headers_for_the_request",
    "اوسكورل_اوسكورل_جلب_سيجف_4_ا_هيديرس": "awscurl.awscurl.get_sigv4a_headers",
    "اوسكورل_اوسكورل_حمّل_اوس_إعداد": "awscurl.awscurl.load_aws_config",
    "اوسكورل_اوسكورل_ريداكت_سيكريتس": "awscurl.awscurl.redact_secrets",
    "اوسكورل_اوسكورل_ريداكت_كانونيكال_ريكويست": "awscurl.awscurl.redact_canonical_request",
    "اوسكورل_اوسكورل_ريداكت_هيدير": "awscurl.awscurl.redact_header",
    "اوسكورل_اوسكورل_ماك_ريكويست": "awscurl.awscurl.make_request",
    "اوسكورل_اوسكورل_مين": "awscurl.awscurl.main",
    "اوسكورل_اوسكورل_نورماليز_ارجس": "awscurl.awscurl.normalize_args",
    "اوسكورل_اوسكورل_ورل_مسار_إلى_قاموس": "awscurl.awscurl.url_path_to_dict",
    "اوسكورل_اوسكورل_ينير_مين": "awscurl.awscurl.inner_main",
    "اوسكورل_وتيلس_سيجن": "awscurl.utils.sign",
    "اوسكورل_وتيلس_شا_256_هاش": "awscurl.utils.sha256_hash",
    "اوسكورل_وتيلس_شا_256_هاش_فور_بيناري_بيانات": "awscurl.utils.sha256_hash_for_binary_data",
}

AWSCURL_CONSTS = {
    "اوسكورل_اوسكورل_IS_فيربوس": "awscurl.awscurl.IS_VERBOSE",
    "اوسكورل_اوسكورل_ريداكتيد_VALUE": "awscurl.awscurl.REDACTED_VALUE",
}

IMPORT_MODULES = ['awscurl', 'awscurl.awscurl', 'awscurl.utils']
IMPORT_CHECK = r"(?<![\w.])(?:awscurl)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AWSCURL_HELP = [
    "# awscurl - مكتبة awscurl للغة APL",
]

_AWSCURL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _awscurl_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AWSCURL_CONSTS:
        return AWSCURL_CONSTS[word]
    if word in AWSCURL_FUNCS:
        return AWSCURL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AWSCURL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AWSCURL_TOKEN.sub(_awscurl_replace, text)
