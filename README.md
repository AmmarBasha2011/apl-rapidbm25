Last updated: 2026-12-19

# مكتبة rapidbm25 للغة APL

مكتبة rapidbm25 للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `rapidbm25`.

## التثبيت

```
عمار مكتبة تحميل rapidbm25
```

أو من داخل مشروعك:

```apl
استورد rapidbm25
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `rapidbm25`، فلازم تكون متسطبة:

```
pip install rapidbm25
```

## الكلمات اللي بتضيفها

**63 عنصراً عربياً** (الدوال: 59، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `رابيد_بي_إم_BM25` | `rapidbm25.BM25` | دالة |
| `رابيد_بي_إم_BM25L` | `rapidbm25.BM25L` | دالة |
| `رابيد_بي_إم_BM25_توب_ن` | `rapidbm25.BM25.top_n` | دالة |
| `رابيد_بي_إم_BM25_توب_ن_كثير` | `rapidbm25.BM25.top_n_many` | دالة |
| `رابيد_بي_إم_BM25_جلب_باتش_سكوريس` | `rapidbm25.BM25.get_batch_scores` | دالة |
| `رابيد_بي_إم_BM25_جلب_توب_ن` | `rapidbm25.BM25.get_top_n` | دالة |
| `رابيد_بي_إم_BM25_جلب_سكوريس` | `rapidbm25.BM25.get_scores` | دالة |
| `رابيد_بي_إم_BM25_جلب_سكوريس_كثير` | `rapidbm25.BM25.get_scores_many` | دالة |
| `رابيد_بي_إم_BM25_حمّل` | `rapidbm25.BM25.load` | دالة |
| `رابيد_بي_إم_BM25_ساف` | `rapidbm25.BM25.save` | دالة |
| `رابيد_بي_إم_BM_25_زائد` | `rapidbm25.BM25Plus` | دالة |
| `رابيد_بي_إم_BM_25_وكابي` | `rapidbm25.BM25Okapi` | دالة |
| `رابيد_بي_إم_تيكستينديكس_اقرأ_ريجولار_وندير_روت` | `rapidbm25.textindex.read_regular_under_root` | دالة |
| `رابيد_بي_إم_تيكستينديكس_الويد_روتس` | `rapidbm25.textindex.allowed_roots` | دالة |
| `رابيد_بي_إم_تيكستينديكس_تشيك_مسار` | `rapidbm25.textindex.check_path` | دالة |
| `رابيد_بي_إم_تيكستينديكس_تكرار_فيليس` | `rapidbm25.textindex.iter_files` | دالة |
| `رابيد_بي_إم_تيكستينديكس_توكينيز` | `rapidbm25.textindex.tokenize` | دالة |
| `رابيد_بي_إم_تيكستينديكس_ذاكرة_مؤقتة_روت` | `rapidbm25.textindex.cache_root` | دالة |
| `رابيد_بي_إم_تيكستينديكس_سنابشوت_ملف` | `rapidbm25.textindex.snapshot_file` | دالة |
| `رابيد_بي_إم_تيكستينديكس_فهرس_فولدير` | `rapidbm25.textindex.index_folder` | دالة |
| `رابيد_بي_إم_تيكستينديكس_مسار_فهرس` | `rapidbm25.textindex.PathIndex` | دالة |
| `رابيد_بي_إم_تيكستينديكس_مسار_فهرس_تزامن` | `rapidbm25.textindex.PathIndex.sync` | دالة |
| `رابيد_بي_إم_تيكستينديكس_مسار_فهرس_حمّل_ذاكرة_مؤقتة` | `rapidbm25.textindex.PathIndex.load_cache` | دالة |
| `رابيد_بي_إم_تيكستينديكس_مسار_فهرس_ساف_ذاكرة_مؤقتة` | `rapidbm25.textindex.PathIndex.save_cache` | دالة |
| `رابيد_بي_إم_تيكستينديكس_مسار_فهرس_سيرتش` | `rapidbm25.textindex.PathIndex.search` | دالة |
| `رابيد_بي_إم_تيكستينديكس_مقطع_بايتات` | `rapidbm25.textindex.chunk_bytes` | دالة |
| `رابيد_بي_إم_تيكستينديكس_مقطع_مسار` | `rapidbm25.textindex.chunk_path` | دالة |
| `رابيد_بي_إم_تيكستينديكس_مقطع_ملف` | `rapidbm25.textindex.chunk_file` | دالة |
| `رابيد_بي_إم_تيكستينديكس_نص_فهرس` | `rapidbm25.textindex.TextIndex` | دالة |
| `رابيد_بي_إم_تيكستينديكس_نص_فهرس_سيرتش` | `rapidbm25.textindex.TextIndex.search` | دالة |
| `رابيد_بي_إم_ليف_ليف_فهرس` | `rapidbm25.live.LiveIndex` | دالة |
| `رابيد_بي_إم_ليف_ليف_فهرس_أضف` | `rapidbm25.live.LiveIndex.add` | دالة |
| `رابيد_بي_إم_ليف_ليف_فهرس_احذف` | `rapidbm25.live.LiveIndex.delete` | دالة |
| `رابيد_بي_إم_ليف_ليف_فهرس_افجدل` | `rapidbm25.live.LiveIndex.avgdl` | دالة |
| `رابيد_بي_إم_ليف_ليف_فهرس_تيكستس` | `rapidbm25.live.LiveIndex.texts` | دالة |
| `رابيد_بي_إم_ليف_ليف_فهرس_جلب_سكوريس` | `rapidbm25.live.LiveIndex.get_scores` | دالة |
| `رابيد_بي_إم_ليف_ليف_فهرس_جلب_سكوريس_كثير` | `rapidbm25.live.LiveIndex.get_scores_many` | دالة |
| `رابيد_بي_إم_ليف_ليف_فهرس_حدّث` | `rapidbm25.live.LiveIndex.update` | دالة |
| `رابيد_بي_إم_ليف_ليف_فهرس_حمّل` | `rapidbm25.live.LiveIndex.load` | دالة |
| `رابيد_بي_إم_ليف_ليف_فهرس_دوك_طول` | `rapidbm25.live.LiveIndex.doc_len` | دالة |
| `رابيد_بي_إم_ليف_ليف_فهرس_دوك_فريقس` | `rapidbm25.live.LiveIndex.doc_freqs` | دالة |
| `رابيد_بي_إم_ليف_ليف_فهرس_ساف` | `rapidbm25.live.LiveIndex.save` | دالة |
| `رابيد_بي_إم_ليف_ليف_فهرس_سيرتش` | `rapidbm25.live.LiveIndex.search` | دالة |
| `رابيد_بي_إم_ليف_ليف_فهرس_سيرتش_تيرمس` | `rapidbm25.live.LiveIndex.search_terms` | دالة |
| `رابيد_بي_إم_ليف_ليف_فهرس_كوربوس` | `rapidbm25.live.LiveIndex.corpus` | دالة |
| `رابيد_بي_إم_ليف_ليف_فهرس_متوسط_يدف` | `rapidbm25.live.LiveIndex.average_idf` | دالة |
| `رابيد_بي_إم_ليف_ليف_فهرس_ميتاداتاس` | `rapidbm25.live.LiveIndex.metadatas` | دالة |
| `رابيد_بي_إم_ليف_ليف_فهرس_يدس` | `rapidbm25.live.LiveIndex.ids` | دالة |
| `رابيد_بي_إم_ليف_ليف_فهرس_يدف` | `rapidbm25.live.LiveIndex.idf` | دالة |
| `رابيد_بي_إم_مكب_سيرفير_استدعاء_تول` | `rapidbm25.mcp_server.call_tool` | دالة |
| `رابيد_بي_إم_مكب_سيرفير_مين` | `rapidbm25.mcp_server.main` | دالة |
| `رابيد_بي_إم_مكب_سيرفير_هاندل` | `rapidbm25.mcp_server.handle` | دالة |
| `رابيد_بي_إم_هيبريد_فوس` | `rapidbm25.hybrid.fuse` | دالة |
| `رابيد_بي_إم_ينتيجراتيونس_لانجتشين_BM_25_ريتريفير` | `rapidbm25.integrations.langchain.BM25Retriever` | دالة |
| `رابيد_بي_إم_ينتيجراتيونس_لانجتشين_BM_25_ريتريفير_حمّل` | `rapidbm25.integrations.langchain.BM25Retriever.load` | دالة |
| `رابيد_بي_إم_ينتيجراتيونس_لانجتشين_BM_25_ريتريفير_ساف` | `rapidbm25.integrations.langchain.BM25Retriever.save` | دالة |
| `رابيد_بي_إم_ينتيجراتيونس_لانجتشين_BM_25_ريتريفير_فروم_تيكستس` | `rapidbm25.integrations.langchain.BM25Retriever.from_texts` | دالة |
| `رابيد_بي_إم_ينتيجراتيونس_لانجتشين_BM_25_ريتريفير_فروم_دوكومينتس` | `rapidbm25.integrations.langchain.BM25Retriever.from_documents` | دالة |
| `رابيد_بي_إم_ينتيجراتيونس_لانجتشين_BM_25_ريتريفير_موديل_بوست_ينيت` | `rapidbm25.integrations.langchain.BM25Retriever.model_post_init` | دالة |
| `رابيد_بي_إم_تيكستينديكس_MAX_FILE_BYTES` | `rapidbm25.textindex.MAX_FILE_BYTES` | ثابت |
| `رابيد_بي_إم_تيكستينديكس_MAX_تشونكس` | `rapidbm25.textindex.MAX_CHUNKS` | ثابت |
| `رابيد_بي_إم_كومبات_افتراضي` | `rapidbm25.COMPAT_DEFAULT` | ثابت |
| `رابيد_بي_إم_مكب_سيرفير_بروتوكول` | `rapidbm25.mcp_server.PROTOCOL` | ثابت |
