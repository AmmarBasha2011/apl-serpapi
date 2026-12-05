"""مولّد تلقائياً — مكتبة serpapi لـ APL.

مكتبة serpapi للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية serpapi، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SERPAPI_FUNCS = {
    "سيربابي_تيكستوي_بريتيفي_جسون": "serpapi.textui.prettify_json",
    "سيربابي_كور_اسينك_كلينت": "serpapi.core.AsyncClient",
    "سيربابي_كور_اسينك_كلينت_اكاونت": "serpapi.core.AsyncClient.account",
    "سيربابي_كور_اسينك_كلينت_سيرتش": "serpapi.core.AsyncClient.search",
    "سيربابي_كور_اسينك_كلينت_سيرتش_ارتشيف": "serpapi.core.AsyncClient.search_archive",
    "سيربابي_كور_اسينك_كلينت_لوكاتيونس": "serpapi.core.AsyncClient.locations",
    "سيربابي_كور_اسينك_كلينت_وبلود_يماج": "serpapi.core.AsyncClient.upload_image",
    "سيربابي_كور_اسينك_كلينت_يكستراكت": "serpapi.core.AsyncClient.extract",
    "سيربابي_كور_كلينت": "serpapi.core.Client",
    "سيربابي_كور_كلينت_اكاونت": "serpapi.core.Client.account",
    "سيربابي_كور_كلينت_سيرتش": "serpapi.core.Client.search",
    "سيربابي_كور_كلينت_سيرتش_ارتشيف": "serpapi.core.Client.search_archive",
    "سيربابي_كور_كلينت_لوكاتيونس": "serpapi.core.Client.locations",
    "سيربابي_كور_كلينت_وبلود_يماج": "serpapi.core.Client.upload_image",
    "سيربابي_كور_كلينت_يكستراكت": "serpapi.core.Client.extract",
    "سيربابي_موديلس_اسينك_سيرب_ريسولتس": "serpapi.models.AsyncSerpResults",
    "سيربابي_موديلس_اسينك_سيرب_ريسولتس_التالي_باج": "serpapi.models.AsyncSerpResults.next_page",
    "سيربابي_موديلس_اسينك_سيرب_ريسولتس_يلد_باجيس": "serpapi.models.AsyncSerpResults.yield_pages",
    "سيربابي_موديلس_سيرب_ريسولتس": "serpapi.models.SerpResults",
    "سيربابي_موديلس_سيرب_ريسولتس_التالي_باج": "serpapi.models.SerpResults.next_page",
    "سيربابي_موديلس_سيرب_ريسولتس_يلد_باجيس": "serpapi.models.SerpResults.yield_pages",
    "سيربابي_هتب_HTTP_كلينت": "serpapi.http.HTTPClient",
    "سيربابي_هتب_HTTP_كلينت_ريكويست": "serpapi.http.HTTPClient.request",
    "سيربابي_هتب_اسينك_HTTP_كلينت": "serpapi.http.AsyncHTTPClient",
    "سيربابي_هتب_اسينك_HTTP_كلينت_اكلوس": "serpapi.http.AsyncHTTPClient.aclose",
    "سيربابي_هتب_اسينك_HTTP_كلينت_ريكويست": "serpapi.http.AsyncHTTPClient.request",
    "سيربابي_هتب_ريس_فور_ستاتوس": "serpapi.http.raise_for_status",
    "سيربابي_وتيلس_ابي_مفتاح_فروم_ينفيرونمينت": "serpapi.utils.api_key_from_environment",
    "سيربابي_يكسيبتيونس_API_مفتاح_نوت_بروفيديد": "serpapi.exceptions.APIKeyNotProvided",
    "سيربابي_يكسيبتيونس_HTTP_خطأ": "serpapi.exceptions.HTTPError",
    "سيربابي_يكسيبتيونس_HTTP_كونيكتيون_خطأ": "serpapi.exceptions.HTTPConnectionError",
    "سيربابي_يكسيبتيونس_سيرب_ابي_خطأ": "serpapi.exceptions.SerpApiError",
    "سيربابي_يكسيبتيونس_سيرتش_ID_نوت_بروفيديد": "serpapi.exceptions.SearchIDNotProvided",
    "سيربابي_يكسيبتيونس_مهلة_خطأ": "serpapi.exceptions.TimeoutError",
}

SERPAPI_CONSTS = {
    "سيربابي_كور_اسينك_كلينت_داشبورد_URL": "serpapi.core.AsyncClient.DASHBOARD_URL",
    "سيربابي_كور_كلينت_داشبورد_URL": "serpapi.core.Client.DASHBOARD_URL",
    "سيربابي_هتب_HTTP_كلينت_BASE_دومين": "serpapi.http.HTTPClient.BASE_DOMAIN",
    "سيربابي_هتب_HTTP_كلينت_USER_AGENT": "serpapi.http.HTTPClient.USER_AGENT",
    "سيربابي_هتب_اسينك_HTTP_كلينت_BASE_دومين": "serpapi.http.AsyncHTTPClient.BASE_DOMAIN",
    "سيربابي_هتب_اسينك_HTTP_كلينت_USER_AGENT": "serpapi.http.AsyncHTTPClient.USER_AGENT",
}

IMPORT_MODULES = ['serpapi', 'serpapi.core', 'serpapi.exceptions', 'serpapi.http', 'serpapi.models', 'serpapi.textui', 'serpapi.utils']
IMPORT_CHECK = r"(?<![\w.])(?:serpapi)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SERPAPI_HELP = [
    "# serpapi - مكتبة serpapi للغة APL",
]

_SERPAPI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _serpapi_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SERPAPI_CONSTS:
        return SERPAPI_CONSTS[word]
    if word in SERPAPI_FUNCS:
        return SERPAPI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SERPAPI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SERPAPI_TOKEN.sub(_serpapi_replace, text)
