"""مولّد تلقائياً — مكتبة alibabacloud_gateway_sls_util لـ APL.

مكتبة alibabacloud_gateway_sls_util للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية alibabacloud_gateway_sls_util، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ALIBABACLOUD_GATEWAY_SLS_UTIL_FUNCS = {
    "اليباباكلاود_جاتيوي_سلس_وتيل_سجل_جمّع_سيرياليزير_سيرياليز_سجل_جمّع_إلى_ب": "alibabacloud_gateway_sls_util.log_group_serializer.serialize_log_group_to_pb",
    "اليباباكلاود_جاتيوي_سلس_وتيل_كلينت_جزيب_ديكومبريس": "alibabacloud_gateway_sls_util.client.gzip_decompress",
    "اليباباكلاود_جاتيوي_سلس_وتيل_كلينت_جزيب_كومبريس": "alibabacloud_gateway_sls_util.client.gzip_compress",
    "اليباباكلاود_جاتيوي_سلس_وتيل_كلينت_زستد_ديكومبريس": "alibabacloud_gateway_sls_util.client.zstd_decompress",
    "اليباباكلاود_جاتيوي_سلس_وتيل_كلينت_زستد_كومبريس": "alibabacloud_gateway_sls_util.client.zstd_compress",
    "اليباباكلاود_جاتيوي_سلس_وتيل_كلينت_كلينت": "alibabacloud_gateway_sls_util.client.Client",
    "اليباباكلاود_جاتيوي_سلس_وتيل_كلينت_كلينت_اقرأ_اند_ونكومبريس_بلوك": "alibabacloud_gateway_sls_util.client.Client.read_and_uncompress_block",
    "اليباباكلاود_جاتيوي_سلس_وتيل_كلينت_كلينت_اقرأ_اند_ونكومبريس_بلوك_اسينك": "alibabacloud_gateway_sls_util.client.Client.read_and_uncompress_block_async",
    "اليباباكلاود_جاتيوي_سلس_وتيل_كلينت_كلينت_بايتات_طول": "alibabacloud_gateway_sls_util.client.Client.bytes_length",
    "اليباباكلاود_جاتيوي_سلس_وتيل_كلينت_كلينت_بايتات_طول_اسينك": "alibabacloud_gateway_sls_util.client.Client.bytes_length_async",
    "اليباباكلاود_جاتيوي_سلس_وتيل_كلينت_كلينت_سيرياليز_سجل_جمّع_إلى_ب": "alibabacloud_gateway_sls_util.client.Client.serialize_log_group_to_pb",
    "اليباباكلاود_جاتيوي_سلس_وتيل_كلينت_كلينت_سيرياليز_سجل_جمّع_إلى_ب_اسينك": "alibabacloud_gateway_sls_util.client.Client.serialize_log_group_to_pb_async",
    "اليباباكلاود_جاتيوي_سلس_وتيل_كلينت_كلينت_كومبريس": "alibabacloud_gateway_sls_util.client.Client.compress",
    "اليباباكلاود_جاتيوي_سلس_وتيل_كلينت_كلينت_كومبريس_اسينك": "alibabacloud_gateway_sls_util.client.Client.compress_async",
    "اليباباكلاود_جاتيوي_سلس_وتيل_كلينت_كلينت_هل_ديكومبريسور_افيلابل": "alibabacloud_gateway_sls_util.client.Client.is_decompressor_available",
    "اليباباكلاود_جاتيوي_سلس_وتيل_كلينت_كلينت_هل_ديكومبريسور_افيلابل_اسينك": "alibabacloud_gateway_sls_util.client.Client.is_decompressor_available_async",
    "اليباباكلاود_جاتيوي_سلس_وتيل_كلينت_كلينت_هل_كومبريسور_افيلابل": "alibabacloud_gateway_sls_util.client.Client.is_compressor_available",
    "اليباباكلاود_جاتيوي_سلس_وتيل_كلينت_كلينت_هل_كومبريسور_افيلابل_اسينك": "alibabacloud_gateway_sls_util.client.Client.is_compressor_available_async",
    "اليباباكلاود_جاتيوي_سلس_وتيل_كلينت_لز_4_ديكومبريس": "alibabacloud_gateway_sls_util.client.lz4_decompress",
    "اليباباكلاود_جاتيوي_سلس_وتيل_كلينت_لز_4_كومبريس": "alibabacloud_gateway_sls_util.client.lz4_compress",
}

ALIBABACLOUD_GATEWAY_SLS_UTIL_CONSTS = {
}

IMPORT_MODULES = ['alibabacloud_gateway_sls_util', 'alibabacloud_gateway_sls_util.client', 'alibabacloud_gateway_sls_util.log_group_serializer']
IMPORT_CHECK = r"(?<![\w.])(?:alibabacloud_gateway_sls_util)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ALIBABACLOUD_GATEWAY_SLS_UTIL_HELP = [
    "# alibabacloud_gateway_sls_util - مكتبة alibabacloud_gateway_sls_util للغة APL",
]

_ALIBABACLOUD_GATEWAY_SLS_UTIL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _alibabacloud_gateway_sls_util_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ALIBABACLOUD_GATEWAY_SLS_UTIL_CONSTS:
        return ALIBABACLOUD_GATEWAY_SLS_UTIL_CONSTS[word]
    if word in ALIBABACLOUD_GATEWAY_SLS_UTIL_FUNCS:
        return ALIBABACLOUD_GATEWAY_SLS_UTIL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ALIBABACLOUD_GATEWAY_SLS_UTIL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ALIBABACLOUD_GATEWAY_SLS_UTIL_TOKEN.sub(_alibabacloud_gateway_sls_util_replace, text)
