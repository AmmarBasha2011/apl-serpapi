Last updated: 2026-12-05

# مكتبة serpapi للغة APL

مكتبة serpapi للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `serpapi`.

## التثبيت

```
عمار مكتبة تحميل serpapi
```

أو من داخل مشروعك:

```apl
استورد serpapi
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `serpapi`، فلازم تكون متسطبة:

```
pip install serpapi
```

## الكلمات اللي بتضيفها

**40 عنصراً عربياً** (الدوال: 34، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سيربابي_تيكستوي_بريتيفي_جسون` | `serpapi.textui.prettify_json` | دالة |
| `سيربابي_كور_اسينك_كلينت` | `serpapi.core.AsyncClient` | دالة |
| `سيربابي_كور_اسينك_كلينت_اكاونت` | `serpapi.core.AsyncClient.account` | دالة |
| `سيربابي_كور_اسينك_كلينت_سيرتش` | `serpapi.core.AsyncClient.search` | دالة |
| `سيربابي_كور_اسينك_كلينت_سيرتش_ارتشيف` | `serpapi.core.AsyncClient.search_archive` | دالة |
| `سيربابي_كور_اسينك_كلينت_لوكاتيونس` | `serpapi.core.AsyncClient.locations` | دالة |
| `سيربابي_كور_اسينك_كلينت_وبلود_يماج` | `serpapi.core.AsyncClient.upload_image` | دالة |
| `سيربابي_كور_اسينك_كلينت_يكستراكت` | `serpapi.core.AsyncClient.extract` | دالة |
| `سيربابي_كور_كلينت` | `serpapi.core.Client` | دالة |
| `سيربابي_كور_كلينت_اكاونت` | `serpapi.core.Client.account` | دالة |
| `سيربابي_كور_كلينت_سيرتش` | `serpapi.core.Client.search` | دالة |
| `سيربابي_كور_كلينت_سيرتش_ارتشيف` | `serpapi.core.Client.search_archive` | دالة |
| `سيربابي_كور_كلينت_لوكاتيونس` | `serpapi.core.Client.locations` | دالة |
| `سيربابي_كور_كلينت_وبلود_يماج` | `serpapi.core.Client.upload_image` | دالة |
| `سيربابي_كور_كلينت_يكستراكت` | `serpapi.core.Client.extract` | دالة |
| `سيربابي_موديلس_اسينك_سيرب_ريسولتس` | `serpapi.models.AsyncSerpResults` | دالة |
| `سيربابي_موديلس_اسينك_سيرب_ريسولتس_التالي_باج` | `serpapi.models.AsyncSerpResults.next_page` | دالة |
| `سيربابي_موديلس_اسينك_سيرب_ريسولتس_يلد_باجيس` | `serpapi.models.AsyncSerpResults.yield_pages` | دالة |
| `سيربابي_موديلس_سيرب_ريسولتس` | `serpapi.models.SerpResults` | دالة |
| `سيربابي_موديلس_سيرب_ريسولتس_التالي_باج` | `serpapi.models.SerpResults.next_page` | دالة |
| `سيربابي_موديلس_سيرب_ريسولتس_يلد_باجيس` | `serpapi.models.SerpResults.yield_pages` | دالة |
| `سيربابي_هتب_HTTP_كلينت` | `serpapi.http.HTTPClient` | دالة |
| `سيربابي_هتب_HTTP_كلينت_ريكويست` | `serpapi.http.HTTPClient.request` | دالة |
| `سيربابي_هتب_اسينك_HTTP_كلينت` | `serpapi.http.AsyncHTTPClient` | دالة |
| `سيربابي_هتب_اسينك_HTTP_كلينت_اكلوس` | `serpapi.http.AsyncHTTPClient.aclose` | دالة |
| `سيربابي_هتب_اسينك_HTTP_كلينت_ريكويست` | `serpapi.http.AsyncHTTPClient.request` | دالة |
| `سيربابي_هتب_ريس_فور_ستاتوس` | `serpapi.http.raise_for_status` | دالة |
| `سيربابي_وتيلس_ابي_مفتاح_فروم_ينفيرونمينت` | `serpapi.utils.api_key_from_environment` | دالة |
| `سيربابي_يكسيبتيونس_API_مفتاح_نوت_بروفيديد` | `serpapi.exceptions.APIKeyNotProvided` | دالة |
| `سيربابي_يكسيبتيونس_HTTP_خطأ` | `serpapi.exceptions.HTTPError` | دالة |
| `سيربابي_يكسيبتيونس_HTTP_كونيكتيون_خطأ` | `serpapi.exceptions.HTTPConnectionError` | دالة |
| `سيربابي_يكسيبتيونس_سيرب_ابي_خطأ` | `serpapi.exceptions.SerpApiError` | دالة |
| `سيربابي_يكسيبتيونس_سيرتش_ID_نوت_بروفيديد` | `serpapi.exceptions.SearchIDNotProvided` | دالة |
| `سيربابي_يكسيبتيونس_مهلة_خطأ` | `serpapi.exceptions.TimeoutError` | دالة |
| `سيربابي_كور_اسينك_كلينت_داشبورد_URL` | `serpapi.core.AsyncClient.DASHBOARD_URL` | ثابت |
| `سيربابي_كور_كلينت_داشبورد_URL` | `serpapi.core.Client.DASHBOARD_URL` | ثابت |
| `سيربابي_هتب_HTTP_كلينت_BASE_دومين` | `serpapi.http.HTTPClient.BASE_DOMAIN` | ثابت |
| `سيربابي_هتب_HTTP_كلينت_USER_AGENT` | `serpapi.http.HTTPClient.USER_AGENT` | ثابت |
| `سيربابي_هتب_اسينك_HTTP_كلينت_BASE_دومين` | `serpapi.http.AsyncHTTPClient.BASE_DOMAIN` | ثابت |
| `سيربابي_هتب_اسينك_HTTP_كلينت_USER_AGENT` | `serpapi.http.AsyncHTTPClient.USER_AGENT` | ثابت |
