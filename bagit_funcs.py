"""مولّد تلقائياً — مكتبة bagit لـ APL.

مكتبة bagit للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bagit، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BAGIT_FUNCS = {
    "باجيت_باج": "bagit.Bag",
    "باجيت_باج_ارجومينت_بارسير": "bagit.BagArgumentParser",
    "باجيت_باج_بيلود_فيليس": "bagit.Bag.payload_files",
    "باجيت_باج_بيلود_ينتريس": "bagit.Bag.payload_entries",
    "باجيت_باج_تاجفيل_ينتريس": "bagit.Bag.tagfile_entries",
    "باجيت_باج_تاجمانيفيست_فيليس": "bagit.Bag.tagmanifest_files",
    "باجيت_باج_خطأ": "bagit.BagError",
    "باجيت_باج_ساف": "bagit.Bag.save",
    "باجيت_باج_فاليدات": "bagit.Bag.validate",
    "باجيت_باج_فاليدات_فيتش": "bagit.Bag.validate_fetch",
    "باجيت_باج_فاليداتيون_خطأ": "bagit.BagValidationError",
    "باجيت_باج_فيتش_ينتريس": "bagit.Bag.fetch_entries",
    "باجيت_باج_فيليس_إلى_بي_فيتشيد": "bagit.Bag.files_to_be_fetched",
    "باجيت_باج_كومبار_فيتش_ويث_فس": "bagit.Bag.compare_fetch_with_fs",
    "باجيت_باج_كومبار_مانيفيستس_ويث_فس": "bagit.Bag.compare_manifests_with_fs",
    "باجيت_باج_مانيفيست_فيليس": "bagit.Bag.manifest_files",
    "باجيت_باج_ميسينج_وبتيونال_تاجفيليس": "bagit.Bag.missing_optional_tagfiles",
    "باجيت_باج_هل_فاليد": "bagit.Bag.is_valid",
    "باجيت_باج_هيدير_اكتيون": "bagit.BagHeaderAction",
    "باجيت_باج_يملك_وكسوم": "bagit.Bag.has_oxum",
    "باجيت_بوسيكس_مولتيبروسيسينج_وركير_ينيتياليزير": "bagit.posix_multiprocessing_worker_initializer",
    "باجيت_بويلد_ونيكود_نورماليزيد_لوكوب_قاموس": "bagit.build_unicode_normalized_lookup_dict",
    "باجيت_تشيكسوم_ميسماتش": "bagit.ChecksumMismatch",
    "باجيت_جد_لغة_دير": "bagit.find_locale_dir",
    "باجيت_جلب_هاشيرس": "bagit.get_hashers",
    "باجيت_جينيرات_مانيفيست_أسطر": "bagit.generate_manifest_lines",
    "باجيت_ماك_باج": "bagit.make_bag",
    "باجيت_ماك_مانيفيستس": "bagit.make_manifests",
    "باجيت_مانيفيست_خطأ_ديتيل": "bagit.ManifestErrorDetail",
    "باجيت_ملف_ميسينج": "bagit.FileMissing",
    "باجيت_ملف_نورماليزاتيون_كونفليكت": "bagit.FileNormalizationConflict",
    "باجيت_مين": "bagit.main",
    "باجيت_نورماليز_ونيكود": "bagit.normalize_unicode",
    "باجيت_ونيكسبيكتيد_ملف": "bagit.UnexpectedFile",
}

BAGIT_CONSTS = {
    "باجيت_HASH_BLOCK_SIZE": "bagit.HASH_BLOCK_SIZE",
    "باجيت_بروجيكت_URL": "bagit.PROJECT_URL",
    "باجيت_فيرسيون": "bagit.VERSION",
    "باجيت_مودول_NAME": "bagit.MODULE_NAME",
    "باجيت_ونيكود_BYTE_ORDER_MARK": "bagit.UNICODE_BYTE_ORDER_MARK",
}

IMPORT_MODULES = ['bagit']
IMPORT_CHECK = r"(?<![\w.])(?:bagit)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BAGIT_HELP = [
    "# bagit - مكتبة bagit للغة APL",
]

_BAGIT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bagit_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BAGIT_CONSTS:
        return BAGIT_CONSTS[word]
    if word in BAGIT_FUNCS:
        return BAGIT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BAGIT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BAGIT_TOKEN.sub(_bagit_replace, text)
