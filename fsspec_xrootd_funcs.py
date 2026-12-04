"""مولّد تلقائياً — مكتبة fsspec_xrootd لـ APL.

مكتبة fsspec_xrootd للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fsspec_xrootd، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FSSPEC_XROOTD_FUNCS = {
    "فسبيك_كسروتد_كسروتد_X_روت_D_ملف": "fsspec_xrootd.xrootd.XRootDFile",
    "فسبيك_كسروتد_كسروتد_X_روت_D_ملف_أغلق": "fsspec_xrootd.xrootd.XRootDFile.close",
    "فسبيك_كسروتد_كسروتد_X_روت_D_ملف_ابحث": "fsspec_xrootd.xrootd.XRootDFile.seek",
    "فسبيك_كسروتد_كسروتد_X_روت_D_ملف_اقرأ": "fsspec_xrootd.xrootd.XRootDFile.read",
    "فسبيك_كسروتد_كسروتد_X_روت_D_ملف_اكتب": "fsspec_xrootd.xrootd.XRootDFile.write",
    "فسبيك_كسروتد_كسروتد_X_روت_D_ملف_سيستيم": "fsspec_xrootd.xrootd.XRootDFileSystem",
    "فسبيك_كسروتد_كسروتد_X_روت_D_ملف_سيستيم_افتح": "fsspec_xrootd.xrootd.XRootDFileSystem.open",
    "فسبيك_كسروتد_كسروتد_X_روت_D_ملف_سيستيم_افتح_اسينك": "fsspec_xrootd.xrootd.XRootDFileSystem.open_async",
    "فسبيك_كسروتد_كسروتد_X_روت_D_ملف_سيستيم_تاوتش": "fsspec_xrootd.xrootd.XRootDFileSystem.touch",
    "فسبيك_كسروتد_كسروتد_X_روت_D_ملف_سيستيم_تشمود": "fsspec_xrootd.xrootd.XRootDFileSystem.chmod",
    "فسبيك_كسروتد_كسروتد_X_روت_D_ملف_سيستيم_تشيكسوم": "fsspec_xrootd.xrootd.XRootDFileSystem.checksum",
    "فسبيك_كسروتد_كسروتد_X_روت_D_ملف_سيستيم_رمدير": "fsspec_xrootd.xrootd.XRootDFileSystem.rmdir",
    "فسبيك_كسروتد_كسروتد_X_روت_D_ملف_سيستيم_مف": "fsspec_xrootd.xrootd.XRootDFileSystem.mv",
    "فسبيك_كسروتد_كسروتد_X_روت_D_ملف_سيستيم_موديفيد": "fsspec_xrootd.xrootd.XRootDFileSystem.modified",
    "فسبيك_كسروتد_كسروتد_X_روت_D_ملف_سيستيم_ونستريب_بروتوكول": "fsspec_xrootd.xrootd.XRootDFileSystem.unstrip_protocol",
    "فسبيك_كسروتد_كسروتد_X_روت_D_ملف_سيستيم_ينفاليدات_ذاكرة_مؤقتة": "fsspec_xrootd.xrootd.XRootDFileSystem.invalidate_cache",
    "فسبيك_كسروتد_كسروتد_X_روت_D_ملف_وريتابل": "fsspec_xrootd.xrootd.XRootDFile.writable",
    "فسبيك_كسروتد_كسروتد_خطأ_كوديس": "fsspec_xrootd.xrootd.ErrorCodes",
    "فسبيك_كسروتد_كسروتد_ريدونلي_ملف_هاندل_ذاكرة_مؤقتة": "fsspec_xrootd.xrootd.ReadonlyFileHandleCache",
    "فسبيك_كسروتد_كسروتد_ريدونلي_ملف_هاندل_ذاكرة_مؤقتة_أغلق": "fsspec_xrootd.xrootd.ReadonlyFileHandleCache.close",
    "فسبيك_كسروتد_كسروتد_ريدونلي_ملف_هاندل_ذاكرة_مؤقتة_أغلق_كل": "fsspec_xrootd.xrootd.ReadonlyFileHandleCache.close_all",
}

FSSPEC_XROOTD_CONSTS = {
    "فسبيك_كسروتد_كسروتد_خطأ_كوديس_ينفاليد_PATH": "fsspec_xrootd.xrootd.ErrorCodes.INVALID_PATH",
}

IMPORT_MODULES = ['fsspec_xrootd', 'fsspec_xrootd.xrootd']
IMPORT_CHECK = r"(?<![\w.])(?:fsspec_xrootd)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FSSPEC_XROOTD_HELP = [
    "# fsspec_xrootd - مكتبة fsspec_xrootd للغة APL",
]

_FSSPEC_XROOTD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fsspec_xrootd_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FSSPEC_XROOTD_CONSTS:
        return FSSPEC_XROOTD_CONSTS[word]
    if word in FSSPEC_XROOTD_FUNCS:
        return FSSPEC_XROOTD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FSSPEC_XROOTD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FSSPEC_XROOTD_TOKEN.sub(_fsspec_xrootd_replace, text)
