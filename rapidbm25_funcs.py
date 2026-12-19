"""مولّد تلقائياً — مكتبة rapidbm25 لـ APL.

مكتبة rapidbm25 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rapidbm25، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RAPIDBM25_FUNCS = {
    "رابيد_بي_إم_BM25": "rapidbm25.BM25",
    "رابيد_بي_إم_BM25L": "rapidbm25.BM25L",
    "رابيد_بي_إم_BM25_توب_ن": "rapidbm25.BM25.top_n",
    "رابيد_بي_إم_BM25_توب_ن_كثير": "rapidbm25.BM25.top_n_many",
    "رابيد_بي_إم_BM25_جلب_باتش_سكوريس": "rapidbm25.BM25.get_batch_scores",
    "رابيد_بي_إم_BM25_جلب_توب_ن": "rapidbm25.BM25.get_top_n",
    "رابيد_بي_إم_BM25_جلب_سكوريس": "rapidbm25.BM25.get_scores",
    "رابيد_بي_إم_BM25_جلب_سكوريس_كثير": "rapidbm25.BM25.get_scores_many",
    "رابيد_بي_إم_BM25_حمّل": "rapidbm25.BM25.load",
    "رابيد_بي_إم_BM25_ساف": "rapidbm25.BM25.save",
    "رابيد_بي_إم_BM_25_زائد": "rapidbm25.BM25Plus",
    "رابيد_بي_إم_BM_25_وكابي": "rapidbm25.BM25Okapi",
    "رابيد_بي_إم_تيكستينديكس_اقرأ_ريجولار_وندير_روت": "rapidbm25.textindex.read_regular_under_root",
    "رابيد_بي_إم_تيكستينديكس_الويد_روتس": "rapidbm25.textindex.allowed_roots",
    "رابيد_بي_إم_تيكستينديكس_تشيك_مسار": "rapidbm25.textindex.check_path",
    "رابيد_بي_إم_تيكستينديكس_تكرار_فيليس": "rapidbm25.textindex.iter_files",
    "رابيد_بي_إم_تيكستينديكس_توكينيز": "rapidbm25.textindex.tokenize",
    "رابيد_بي_إم_تيكستينديكس_ذاكرة_مؤقتة_روت": "rapidbm25.textindex.cache_root",
    "رابيد_بي_إم_تيكستينديكس_سنابشوت_ملف": "rapidbm25.textindex.snapshot_file",
    "رابيد_بي_إم_تيكستينديكس_فهرس_فولدير": "rapidbm25.textindex.index_folder",
    "رابيد_بي_إم_تيكستينديكس_مسار_فهرس": "rapidbm25.textindex.PathIndex",
    "رابيد_بي_إم_تيكستينديكس_مسار_فهرس_تزامن": "rapidbm25.textindex.PathIndex.sync",
    "رابيد_بي_إم_تيكستينديكس_مسار_فهرس_حمّل_ذاكرة_مؤقتة": "rapidbm25.textindex.PathIndex.load_cache",
    "رابيد_بي_إم_تيكستينديكس_مسار_فهرس_ساف_ذاكرة_مؤقتة": "rapidbm25.textindex.PathIndex.save_cache",
    "رابيد_بي_إم_تيكستينديكس_مسار_فهرس_سيرتش": "rapidbm25.textindex.PathIndex.search",
    "رابيد_بي_إم_تيكستينديكس_مقطع_بايتات": "rapidbm25.textindex.chunk_bytes",
    "رابيد_بي_إم_تيكستينديكس_مقطع_مسار": "rapidbm25.textindex.chunk_path",
    "رابيد_بي_إم_تيكستينديكس_مقطع_ملف": "rapidbm25.textindex.chunk_file",
    "رابيد_بي_إم_تيكستينديكس_نص_فهرس": "rapidbm25.textindex.TextIndex",
    "رابيد_بي_إم_تيكستينديكس_نص_فهرس_سيرتش": "rapidbm25.textindex.TextIndex.search",
    "رابيد_بي_إم_ليف_ليف_فهرس": "rapidbm25.live.LiveIndex",
    "رابيد_بي_إم_ليف_ليف_فهرس_أضف": "rapidbm25.live.LiveIndex.add",
    "رابيد_بي_إم_ليف_ليف_فهرس_احذف": "rapidbm25.live.LiveIndex.delete",
    "رابيد_بي_إم_ليف_ليف_فهرس_افجدل": "rapidbm25.live.LiveIndex.avgdl",
    "رابيد_بي_إم_ليف_ليف_فهرس_تيكستس": "rapidbm25.live.LiveIndex.texts",
    "رابيد_بي_إم_ليف_ليف_فهرس_جلب_سكوريس": "rapidbm25.live.LiveIndex.get_scores",
    "رابيد_بي_إم_ليف_ليف_فهرس_جلب_سكوريس_كثير": "rapidbm25.live.LiveIndex.get_scores_many",
    "رابيد_بي_إم_ليف_ليف_فهرس_حدّث": "rapidbm25.live.LiveIndex.update",
    "رابيد_بي_إم_ليف_ليف_فهرس_حمّل": "rapidbm25.live.LiveIndex.load",
    "رابيد_بي_إم_ليف_ليف_فهرس_دوك_طول": "rapidbm25.live.LiveIndex.doc_len",
    "رابيد_بي_إم_ليف_ليف_فهرس_دوك_فريقس": "rapidbm25.live.LiveIndex.doc_freqs",
    "رابيد_بي_إم_ليف_ليف_فهرس_ساف": "rapidbm25.live.LiveIndex.save",
    "رابيد_بي_إم_ليف_ليف_فهرس_سيرتش": "rapidbm25.live.LiveIndex.search",
    "رابيد_بي_إم_ليف_ليف_فهرس_سيرتش_تيرمس": "rapidbm25.live.LiveIndex.search_terms",
    "رابيد_بي_إم_ليف_ليف_فهرس_كوربوس": "rapidbm25.live.LiveIndex.corpus",
    "رابيد_بي_إم_ليف_ليف_فهرس_متوسط_يدف": "rapidbm25.live.LiveIndex.average_idf",
    "رابيد_بي_إم_ليف_ليف_فهرس_ميتاداتاس": "rapidbm25.live.LiveIndex.metadatas",
    "رابيد_بي_إم_ليف_ليف_فهرس_يدس": "rapidbm25.live.LiveIndex.ids",
    "رابيد_بي_إم_ليف_ليف_فهرس_يدف": "rapidbm25.live.LiveIndex.idf",
    "رابيد_بي_إم_مكب_سيرفير_استدعاء_تول": "rapidbm25.mcp_server.call_tool",
    "رابيد_بي_إم_مكب_سيرفير_مين": "rapidbm25.mcp_server.main",
    "رابيد_بي_إم_مكب_سيرفير_هاندل": "rapidbm25.mcp_server.handle",
    "رابيد_بي_إم_هيبريد_فوس": "rapidbm25.hybrid.fuse",
    "رابيد_بي_إم_ينتيجراتيونس_لانجتشين_BM_25_ريتريفير": "rapidbm25.integrations.langchain.BM25Retriever",
    "رابيد_بي_إم_ينتيجراتيونس_لانجتشين_BM_25_ريتريفير_حمّل": "rapidbm25.integrations.langchain.BM25Retriever.load",
    "رابيد_بي_إم_ينتيجراتيونس_لانجتشين_BM_25_ريتريفير_ساف": "rapidbm25.integrations.langchain.BM25Retriever.save",
    "رابيد_بي_إم_ينتيجراتيونس_لانجتشين_BM_25_ريتريفير_فروم_تيكستس": "rapidbm25.integrations.langchain.BM25Retriever.from_texts",
    "رابيد_بي_إم_ينتيجراتيونس_لانجتشين_BM_25_ريتريفير_فروم_دوكومينتس": "rapidbm25.integrations.langchain.BM25Retriever.from_documents",
    "رابيد_بي_إم_ينتيجراتيونس_لانجتشين_BM_25_ريتريفير_موديل_بوست_ينيت": "rapidbm25.integrations.langchain.BM25Retriever.model_post_init",
}

RAPIDBM25_CONSTS = {
    "رابيد_بي_إم_تيكستينديكس_MAX_FILE_BYTES": "rapidbm25.textindex.MAX_FILE_BYTES",
    "رابيد_بي_إم_تيكستينديكس_MAX_تشونكس": "rapidbm25.textindex.MAX_CHUNKS",
    "رابيد_بي_إم_كومبات_افتراضي": "rapidbm25.COMPAT_DEFAULT",
    "رابيد_بي_إم_مكب_سيرفير_بروتوكول": "rapidbm25.mcp_server.PROTOCOL",
}

IMPORT_MODULES = ['rapidbm25', 'rapidbm25.hybrid', 'rapidbm25.integrations.langchain', 'rapidbm25.live', 'rapidbm25.mcp_server', 'rapidbm25.textindex']
IMPORT_CHECK = r"(?<![\w.])(?:rapidbm25)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RAPIDBM25_HELP = [
    "# rapidbm25 - مكتبة rapidbm25 للغة APL",
]

_RAPIDBM25_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rapidbm25_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RAPIDBM25_CONSTS:
        return RAPIDBM25_CONSTS[word]
    if word in RAPIDBM25_FUNCS:
        return RAPIDBM25_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RAPIDBM25_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RAPIDBM25_TOKEN.sub(_rapidbm25_replace, text)
