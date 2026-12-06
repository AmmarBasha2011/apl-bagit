# مكتبة bagit للغة APL

مكتبة bagit للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `bagit`.

## التثبيت

```
عمار مكتبة تحميل bagit
```

أو من داخل مشروعك:

```apl
استورد bagit
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `bagit`، فلازم تكون متسطبة:

```
pip install bagit
```

## الكلمات اللي بتضيفها

**39 عنصراً عربياً** (الدوال: 34، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `باجيت_باج` | `bagit.Bag` | دالة |
| `باجيت_باج_ارجومينت_بارسير` | `bagit.BagArgumentParser` | دالة |
| `باجيت_باج_بيلود_فيليس` | `bagit.Bag.payload_files` | دالة |
| `باجيت_باج_بيلود_ينتريس` | `bagit.Bag.payload_entries` | دالة |
| `باجيت_باج_تاجفيل_ينتريس` | `bagit.Bag.tagfile_entries` | دالة |
| `باجيت_باج_تاجمانيفيست_فيليس` | `bagit.Bag.tagmanifest_files` | دالة |
| `باجيت_باج_خطأ` | `bagit.BagError` | دالة |
| `باجيت_باج_ساف` | `bagit.Bag.save` | دالة |
| `باجيت_باج_فاليدات` | `bagit.Bag.validate` | دالة |
| `باجيت_باج_فاليدات_فيتش` | `bagit.Bag.validate_fetch` | دالة |
| `باجيت_باج_فاليداتيون_خطأ` | `bagit.BagValidationError` | دالة |
| `باجيت_باج_فيتش_ينتريس` | `bagit.Bag.fetch_entries` | دالة |
| `باجيت_باج_فيليس_إلى_بي_فيتشيد` | `bagit.Bag.files_to_be_fetched` | دالة |
| `باجيت_باج_كومبار_فيتش_ويث_فس` | `bagit.Bag.compare_fetch_with_fs` | دالة |
| `باجيت_باج_كومبار_مانيفيستس_ويث_فس` | `bagit.Bag.compare_manifests_with_fs` | دالة |
| `باجيت_باج_مانيفيست_فيليس` | `bagit.Bag.manifest_files` | دالة |
| `باجيت_باج_ميسينج_وبتيونال_تاجفيليس` | `bagit.Bag.missing_optional_tagfiles` | دالة |
| `باجيت_باج_هل_فاليد` | `bagit.Bag.is_valid` | دالة |
| `باجيت_باج_هيدير_اكتيون` | `bagit.BagHeaderAction` | دالة |
| `باجيت_باج_يملك_وكسوم` | `bagit.Bag.has_oxum` | دالة |
| `باجيت_بوسيكس_مولتيبروسيسينج_وركير_ينيتياليزير` | `bagit.posix_multiprocessing_worker_initializer` | دالة |
| `باجيت_بويلد_ونيكود_نورماليزيد_لوكوب_قاموس` | `bagit.build_unicode_normalized_lookup_dict` | دالة |
| `باجيت_تشيكسوم_ميسماتش` | `bagit.ChecksumMismatch` | دالة |
| `باجيت_جد_لغة_دير` | `bagit.find_locale_dir` | دالة |
| `باجيت_جلب_هاشيرس` | `bagit.get_hashers` | دالة |
| `باجيت_جينيرات_مانيفيست_أسطر` | `bagit.generate_manifest_lines` | دالة |
| `باجيت_ماك_باج` | `bagit.make_bag` | دالة |
| `باجيت_ماك_مانيفيستس` | `bagit.make_manifests` | دالة |
| `باجيت_مانيفيست_خطأ_ديتيل` | `bagit.ManifestErrorDetail` | دالة |
| `باجيت_ملف_ميسينج` | `bagit.FileMissing` | دالة |
| `باجيت_ملف_نورماليزاتيون_كونفليكت` | `bagit.FileNormalizationConflict` | دالة |
| `باجيت_مين` | `bagit.main` | دالة |
| `باجيت_نورماليز_ونيكود` | `bagit.normalize_unicode` | دالة |
| `باجيت_ونيكسبيكتيد_ملف` | `bagit.UnexpectedFile` | دالة |
| `باجيت_HASH_BLOCK_SIZE` | `bagit.HASH_BLOCK_SIZE` | ثابت |
| `باجيت_بروجيكت_URL` | `bagit.PROJECT_URL` | ثابت |
| `باجيت_فيرسيون` | `bagit.VERSION` | ثابت |
| `باجيت_مودول_NAME` | `bagit.MODULE_NAME` | ثابت |
| `باجيت_ونيكود_BYTE_ORDER_MARK` | `bagit.UNICODE_BYTE_ORDER_MARK` | ثابت |
