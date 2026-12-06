"""مولّد تلقائياً — مكتبة granular لـ APL.

مكتبة granular للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية granular، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GRANULAR_FUNCS = {
    "جرانولار_باج_باج_ريدير": "granular.bag.BagReader",
    "جرانولار_باج_باج_ريدير_أغلق": "granular.bag.BagReader.close",
    "جرانولار_باج_باج_ريدير_انسخ": "granular.bag.BagReader.copy",
    "جرانولار_باج_باج_وريتير": "granular.bag.BagWriter",
    "جرانولار_باج_باج_وريتير_أغلق": "granular.bag.BagWriter.close",
    "جرانولار_باج_باج_وريتير_ألحق": "granular.bag.BagWriter.append",
    "جرانولار_باج_باج_وريتير_فلوش": "granular.bag.BagWriter.flush",
    "جرانولار_باج_بوفير_عرض": "granular.bag.BufferView",
    "جرانولار_باج_بوفير_عرض_أغلق": "granular.bag.BufferView.close",
    "جرانولار_باج_بوفير_عرض_ابحث": "granular.bag.BufferView.seek",
    "جرانولار_باج_بوفير_عرض_اقرأ": "granular.bag.BufferView.read",
    "جرانولار_باج_بوفير_عرض_تيل": "granular.bag.BufferView.tell",
    "جرانولار_باج_شاريد_بوفير": "granular.bag.SharedBuffer",
    "جرانولار_باج_شاريد_بوفير_أغلق": "granular.bag.SharedBuffer.close",
    "جرانولار_باج_شاريد_بوفير_افتح": "granular.bag.SharedBuffer.open",
    "جرانولار_باج_يسباث": "granular.bag.ispath",
    "جرانولار_داتاسيت_داتاسيت_ريدير": "granular.dataset.DatasetReader",
    "جرانولار_داتاسيت_داتاسيت_ريدير_أغلق": "granular.dataset.DatasetReader.close",
    "جرانولار_داتاسيت_داتاسيت_ريدير_انسخ": "granular.dataset.DatasetReader.copy",
    "جرانولار_داتاسيت_داتاسيت_وريتير": "granular.dataset.DatasetWriter",
    "جرانولار_داتاسيت_داتاسيت_وريتير_أغلق": "granular.dataset.DatasetWriter.close",
    "جرانولار_داتاسيت_داتاسيت_وريتير_ألحق": "granular.dataset.DatasetWriter.append",
    "جرانولار_داتاسيت_داتاسيت_وريتير_فلوش": "granular.dataset.DatasetWriter.flush",
    "جرانولار_ساورسيس_ترانسفورم": "granular.sources.Transform",
    "جرانولار_ساورسيس_ترونكات": "granular.sources.Truncate",
    "جرانولار_ساورسيس_تشابك": "granular.sources.Interleave",
    "جرانولار_ساورسيس_عينة": "granular.sources.Sample",
    "جرانولار_ساورسيس_كونفيرت": "granular.sources.convert",
    "جرانولار_ساورسيس_ميكس": "granular.sources.Mix",
    "جرانولار_ساورسيس_يبوتشس": "granular.sources.Epochs",
    "جرانولار_شارديد_شارديد_داتاسيت_ريدير": "granular.sharded.ShardedDatasetReader",
    "جرانولار_شارديد_شارديد_داتاسيت_ريدير_أغلق": "granular.sharded.ShardedDatasetReader.close",
    "جرانولار_شارديد_شارديد_داتاسيت_ريدير_انسخ": "granular.sharded.ShardedDatasetReader.copy",
    "جرانولار_شارديد_شارديد_داتاسيت_وريتير": "granular.sharded.ShardedDatasetWriter",
    "جرانولار_شارديد_شارديد_داتاسيت_وريتير_أغلق": "granular.sharded.ShardedDatasetWriter.close",
    "جرانولار_شارديد_شارديد_داتاسيت_وريتير_ألحق": "granular.sharded.ShardedDatasetWriter.append",
    "جرانولار_شارديد_شارديد_داتاسيت_وريتير_فلوش": "granular.sharded.ShardedDatasetWriter.flush",
    "جرانولار_فورماتس_ديكود_اري": "granular.formats.decode_array",
    "جرانولار_فورماتس_ديكود_تري": "granular.formats.decode_tree",
    "جرانولار_فورماتس_ديكود_صحيح": "granular.formats.decode_int",
    "جرانولار_فورماتس_ديكود_فيديو": "granular.formats.decode_video",
    "جرانولار_فورماتس_ديكود_يماج": "granular.formats.decode_image",
    "جرانولار_فورماتس_ينكود_اري": "granular.formats.encode_array",
    "جرانولار_فورماتس_ينكود_تري": "granular.formats.encode_tree",
    "جرانولار_فورماتس_ينكود_صحيح": "granular.formats.encode_int",
    "جرانولار_فورماتس_ينكود_فيديو": "granular.formats.encode_video",
    "جرانولار_فورماتس_ينكود_يماج": "granular.formats.encode_image",
    "جرانولار_لودير_شاريد_اري": "granular.loader.SharedArray",
    "جرانولار_لودير_شاريد_اري_أغلق": "granular.loader.SharedArray.close",
    "جرانولار_لودير_شاريد_اري_نتيجة": "granular.loader.SharedArray.result",
    "جرانولار_لودير_لودير": "granular.loader.Loader",
    "جرانولار_لودير_لودير_أغلق": "granular.loader.Loader.close",
    "جرانولار_لودير_لودير_حمّل": "granular.loader.Loader.load",
    "جرانولار_لودير_لودير_ساف": "granular.loader.Loader.save",
    "جرانولار_لودير_لودير_سبيك": "granular.loader.Loader.spec",
    "جرانولار_وتيلس_كلوسينج": "granular.utils.Closing",
}

GRANULAR_CONSTS = {
    "جرانولار_باج_شاريد_بوفير_ينابل": "granular.bag.SharedBuffer.ENABLE",
}

IMPORT_MODULES = ['granular', 'granular.bag', 'granular.dataset', 'granular.formats', 'granular.loader', 'granular.sharded', 'granular.sources', 'granular.utils']
IMPORT_CHECK = r"(?<![\w.])(?:granular)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GRANULAR_HELP = [
    "# granular - مكتبة granular للغة APL",
]

_GRANULAR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _granular_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GRANULAR_CONSTS:
        return GRANULAR_CONSTS[word]
    if word in GRANULAR_FUNCS:
        return GRANULAR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GRANULAR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GRANULAR_TOKEN.sub(_granular_replace, text)
