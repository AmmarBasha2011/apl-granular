Last updated: 2026-12-06

# مكتبة granular للغة APL

مكتبة granular للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `granular`.

## التثبيت

```
عمار مكتبة تحميل granular
```

أو من داخل مشروعك:

```apl
استورد granular
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `granular`، فلازم تكون متسطبة:

```
pip install granular
```

## الكلمات اللي بتضيفها

**57 عنصراً عربياً** (الدوال: 56، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جرانولار_باج_باج_ريدير` | `granular.bag.BagReader` | دالة |
| `جرانولار_باج_باج_ريدير_أغلق` | `granular.bag.BagReader.close` | دالة |
| `جرانولار_باج_باج_ريدير_انسخ` | `granular.bag.BagReader.copy` | دالة |
| `جرانولار_باج_باج_وريتير` | `granular.bag.BagWriter` | دالة |
| `جرانولار_باج_باج_وريتير_أغلق` | `granular.bag.BagWriter.close` | دالة |
| `جرانولار_باج_باج_وريتير_ألحق` | `granular.bag.BagWriter.append` | دالة |
| `جرانولار_باج_باج_وريتير_فلوش` | `granular.bag.BagWriter.flush` | دالة |
| `جرانولار_باج_بوفير_عرض` | `granular.bag.BufferView` | دالة |
| `جرانولار_باج_بوفير_عرض_أغلق` | `granular.bag.BufferView.close` | دالة |
| `جرانولار_باج_بوفير_عرض_ابحث` | `granular.bag.BufferView.seek` | دالة |
| `جرانولار_باج_بوفير_عرض_اقرأ` | `granular.bag.BufferView.read` | دالة |
| `جرانولار_باج_بوفير_عرض_تيل` | `granular.bag.BufferView.tell` | دالة |
| `جرانولار_باج_شاريد_بوفير` | `granular.bag.SharedBuffer` | دالة |
| `جرانولار_باج_شاريد_بوفير_أغلق` | `granular.bag.SharedBuffer.close` | دالة |
| `جرانولار_باج_شاريد_بوفير_افتح` | `granular.bag.SharedBuffer.open` | دالة |
| `جرانولار_باج_يسباث` | `granular.bag.ispath` | دالة |
| `جرانولار_داتاسيت_داتاسيت_ريدير` | `granular.dataset.DatasetReader` | دالة |
| `جرانولار_داتاسيت_داتاسيت_ريدير_أغلق` | `granular.dataset.DatasetReader.close` | دالة |
| `جرانولار_داتاسيت_داتاسيت_ريدير_انسخ` | `granular.dataset.DatasetReader.copy` | دالة |
| `جرانولار_داتاسيت_داتاسيت_وريتير` | `granular.dataset.DatasetWriter` | دالة |
| `جرانولار_داتاسيت_داتاسيت_وريتير_أغلق` | `granular.dataset.DatasetWriter.close` | دالة |
| `جرانولار_داتاسيت_داتاسيت_وريتير_ألحق` | `granular.dataset.DatasetWriter.append` | دالة |
| `جرانولار_داتاسيت_داتاسيت_وريتير_فلوش` | `granular.dataset.DatasetWriter.flush` | دالة |
| `جرانولار_ساورسيس_ترانسفورم` | `granular.sources.Transform` | دالة |
| `جرانولار_ساورسيس_ترونكات` | `granular.sources.Truncate` | دالة |
| `جرانولار_ساورسيس_تشابك` | `granular.sources.Interleave` | دالة |
| `جرانولار_ساورسيس_عينة` | `granular.sources.Sample` | دالة |
| `جرانولار_ساورسيس_كونفيرت` | `granular.sources.convert` | دالة |
| `جرانولار_ساورسيس_ميكس` | `granular.sources.Mix` | دالة |
| `جرانولار_ساورسيس_يبوتشس` | `granular.sources.Epochs` | دالة |
| `جرانولار_شارديد_شارديد_داتاسيت_ريدير` | `granular.sharded.ShardedDatasetReader` | دالة |
| `جرانولار_شارديد_شارديد_داتاسيت_ريدير_أغلق` | `granular.sharded.ShardedDatasetReader.close` | دالة |
| `جرانولار_شارديد_شارديد_داتاسيت_ريدير_انسخ` | `granular.sharded.ShardedDatasetReader.copy` | دالة |
| `جرانولار_شارديد_شارديد_داتاسيت_وريتير` | `granular.sharded.ShardedDatasetWriter` | دالة |
| `جرانولار_شارديد_شارديد_داتاسيت_وريتير_أغلق` | `granular.sharded.ShardedDatasetWriter.close` | دالة |
| `جرانولار_شارديد_شارديد_داتاسيت_وريتير_ألحق` | `granular.sharded.ShardedDatasetWriter.append` | دالة |
| `جرانولار_شارديد_شارديد_داتاسيت_وريتير_فلوش` | `granular.sharded.ShardedDatasetWriter.flush` | دالة |
| `جرانولار_فورماتس_ديكود_اري` | `granular.formats.decode_array` | دالة |
| `جرانولار_فورماتس_ديكود_تري` | `granular.formats.decode_tree` | دالة |
| `جرانولار_فورماتس_ديكود_صحيح` | `granular.formats.decode_int` | دالة |
| `جرانولار_فورماتس_ديكود_فيديو` | `granular.formats.decode_video` | دالة |
| `جرانولار_فورماتس_ديكود_يماج` | `granular.formats.decode_image` | دالة |
| `جرانولار_فورماتس_ينكود_اري` | `granular.formats.encode_array` | دالة |
| `جرانولار_فورماتس_ينكود_تري` | `granular.formats.encode_tree` | دالة |
| `جرانولار_فورماتس_ينكود_صحيح` | `granular.formats.encode_int` | دالة |
| `جرانولار_فورماتس_ينكود_فيديو` | `granular.formats.encode_video` | دالة |
| `جرانولار_فورماتس_ينكود_يماج` | `granular.formats.encode_image` | دالة |
| `جرانولار_لودير_شاريد_اري` | `granular.loader.SharedArray` | دالة |
| `جرانولار_لودير_شاريد_اري_أغلق` | `granular.loader.SharedArray.close` | دالة |
| `جرانولار_لودير_شاريد_اري_نتيجة` | `granular.loader.SharedArray.result` | دالة |
| `جرانولار_لودير_لودير` | `granular.loader.Loader` | دالة |
| `جرانولار_لودير_لودير_أغلق` | `granular.loader.Loader.close` | دالة |
| `جرانولار_لودير_لودير_حمّل` | `granular.loader.Loader.load` | دالة |
| `جرانولار_لودير_لودير_ساف` | `granular.loader.Loader.save` | دالة |
| `جرانولار_لودير_لودير_سبيك` | `granular.loader.Loader.spec` | دالة |
| `جرانولار_وتيلس_كلوسينج` | `granular.utils.Closing` | دالة |
| `جرانولار_باج_شاريد_بوفير_ينابل` | `granular.bag.SharedBuffer.ENABLE` | ثابت |
