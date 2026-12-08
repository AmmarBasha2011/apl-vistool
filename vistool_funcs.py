"""مولّد تلقائياً — مكتبة vistool لـ APL.

مكتبة vistool للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية vistool، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VISTOOL_FUNCS = {
    "فيستول_دونلود_حمّل_كسف": "vistool.download.load_csv",
    "فيستول_دونلود_حمّل_يكسيل": "vistool.download.load_excel",
    "فيستول_دونلود_دونلود_كسف": "vistool.download.download_csv",
    "فيستول_دونلود_دونلود_ملف": "vistool.download.download_file",
    "فيستول_دونلود_سوماريز_بيانات": "vistool.download.summarize_data",
    "فيستول_فيسواليز_بلوت_سطر": "vistool.visualize.plot_line",
    "فيستول_فيسواليز_بلوت_سكاتير": "vistool.visualize.plot_scatter",
    "فيستول_فيسواليز_بلوت_كوريلاتيون_ماتريكس": "vistool.visualize.plot_correlation_matrix",
    "فيستول_فيسواليز_بلوت_هيستوجرام": "vistool.visualize.plot_histogram",
    "فيستول_فيسواليز_بلوت_وفيرلي": "vistool.visualize.plot_overlay",
    "فيستول_كومبين_كونكات_داتاسيتس": "vistool.combine.concat_datasets",
    "فيستول_كومبين_ميرج_داتاسيتس": "vistool.combine.merge_datasets",
    "فيستول_ورانجل_رينام_كولومنس": "vistool.wrangle.rename_columns",
    "فيستول_ورانجل_رينام_كولومنس_ينتيراكتيف": "vistool.wrangle.rename_columns_interactive",
    "فيستول_ورانجل_صفّي_بيانات": "vistool.wrangle.filter_data",
    "فيستول_ورانجل_صفّي_بيانات_ينتيراكتيف": "vistool.wrangle.filter_data_interactive",
    "فيستول_ورانجل_كلين_بيانات": "vistool.wrangle.clean_data",
    "فيستول_ورانجل_كلين_بيانات_ينتيراكتيف": "vistool.wrangle.clean_data_interactive",
    "فيستول_ورانجل_لابيل_ينكود": "vistool.wrangle.label_encode",
    "فيستول_ورانجل_لابيل_ينكود_ينتيراكتيف": "vistool.wrangle.label_encode_interactive",
}

VISTOOL_CONSTS = {
}

IMPORT_MODULES = ['vistool', 'vistool.combine', 'vistool.download', 'vistool.visualize', 'vistool.wrangle']
IMPORT_CHECK = r"(?<![\w.])(?:vistool)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VISTOOL_HELP = [
    "# vistool - مكتبة vistool للغة APL",
]

_VISTOOL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _vistool_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VISTOOL_CONSTS:
        return VISTOOL_CONSTS[word]
    if word in VISTOOL_FUNCS:
        return VISTOOL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VISTOOL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VISTOOL_TOKEN.sub(_vistool_replace, text)
