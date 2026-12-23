"""مولّد تلقائياً — مكتبة diffctx لـ APL.

مكتبة diffctx للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية diffctx، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DIFFCTX_FUNCS = {
    "مكتبة_إلى_جسون": "diffctx.to_json",
    "مكتبة_إلى_ماركدون": "diffctx.to_markdown",
    "مكتبة_إلى_نص": "diffctx.to_text",
    "مكتبة_إلى_يامل": "diffctx.to_yaml",
    "مكتبة_تري_برينتابل": "diffctx.tree.printable",
    "مكتبة_تري_بويلد_تري": "diffctx.tree.build_tree",
    "مكتبة_تري_تري_بويلد_كونتيكست": "diffctx.tree.TreeBuildContext",
    "مكتبة_تري_تري_بويلد_كونتيكست_هل_اوتبوت_ملف": "diffctx.tree.TreeBuildContext.is_output_file",
    "مكتبة_تري_ريداكتيون_إجمالي": "diffctx.tree.redaction_total",
    "مكتبة_تري_ضبط_ملف_كونتينت": "diffctx.tree.set_file_content",
    "مكتبة_توكينس_برينت_توكين_سوماري": "diffctx.tokens.print_token_summary",
    "مكتبة_توكينس_توكين_عدد_نتيجة": "diffctx.tokens.TokenCountResult",
    "مكتبة_توكينس_عدد_توكينس": "diffctx.tokens.count_tokens",
    "مكتبة_طبّق_ديريكتوري": "diffctx.map_directory",
    "مكتبة_كلي_بارس_ارجس": "diffctx.cli.parse_args",
    "مكتبة_كلي_بارسيد_ارجس": "diffctx.cli.ParsedArgs",
    "مكتبة_كلي_جراف_ارجس": "diffctx.cli.GraphArgs",
    "مكتبة_كلي_مين": "diffctx.cli.main",
    "مكتبة_كليبورد_انسخ_إلى_كليبورد": "diffctx.clipboard.copy_to_clipboard",
    "مكتبة_كليبورد_ديتيكت_كليبورد_كوماند": "diffctx.clipboard.detect_clipboard_command",
    "مكتبة_كليبورد_كليبورد_افيلابل": "diffctx.clipboard.clipboard_available",
    "مكتبة_كليبورد_كليبورد_خطأ": "diffctx.clipboard.ClipboardError",
    "مكتبة_لوجير_سيتوب_تسجيل": "diffctx.logger.setup_logging",
    "مكتبة_مكب_سيرفير_ديفكتكس_كونتيكست": "diffctx.mcp.server.diffctx_context",
    "مكتبة_مكب_سيرفير_ريبورتس_ريفوسالس": "diffctx.mcp.server.reports_refusals",
    "مكتبة_مكب_سيرفير_ريجيستير_ليجاسي_تولس": "diffctx.mcp.server.register_legacy_tools",
    "مكتبة_مكب_سيرفير_شغّل_سيرفير": "diffctx.mcp.server.run_server",
    "مكتبة_مكب_سيكوريتي_فاليدات_دير_مسار": "diffctx.mcp.security.validate_dir_path",
    "مكتبة_مكب_سيكوريتي_فاليدات_ريبو_مسار": "diffctx.mcp.security.validate_repo_path",
    "مكتبة_مكب_سيكوريتي_فاليدات_سكوب": "diffctx.mcp.security.validate_scope",
    "مكتبة_مكب_فيتش_بارس_فراجمينت_يد": "diffctx.mcp.fetch.parse_fragment_id",
    "مكتبة_مكب_فيتش_فراجمينت_ريف": "diffctx.mcp.fetch.FragmentRef",
    "مكتبة_مكب_فيتش_فيتش_فراجمينتس": "diffctx.mcp.fetch.fetch_fragments",
    "مكتبة_مكب_فيتش_فيتش_نتيجة": "diffctx.mcp.fetch.FetchResult",
    "مكتبة_مكب_فيتش_فيتش_نتيجة_2": "diffctx.mcp.fetch.fetch_result",
    "مكتبة_مكب_فيتش_نهاية_ريفيسيون": "diffctx.mcp.fetch.end_revision",
    "مكتبة_مكب_فيتش_ويثهيلد_ضبط": "diffctx.mcp.fetch.withheld_set",
    "مكتبة_مكب_لاونتش_مين": "diffctx.mcp.launch.main",
    "مكتبة_مكب_ليجاسي_جلب_تري_طبّق": "diffctx.mcp.legacy.get_tree_map",
    "مكتبة_مكب_ليجاسي_جلب_ملف_كونتيكست": "diffctx.mcp.legacy.get_file_context",
    "مكتبة_مكب_ليجاسي_ريجيستير": "diffctx.mcp.legacy.register",
    "مكتبة_وريتير_اكتب_تري_جسون": "diffctx.writer.write_tree_json",
    "مكتبة_وريتير_اكتب_تري_ماركدون": "diffctx.writer.write_tree_markdown",
    "مكتبة_وريتير_اكتب_تري_نص": "diffctx.writer.write_tree_text",
    "مكتبة_وريتير_اكتب_تري_يامل": "diffctx.writer.write_tree_yaml",
    "مكتبة_وريتير_اكتب_نص_إلى_ملف": "diffctx.writer.write_string_to_file",
    "مكتبة_وريتير_تري_إلى_نص": "diffctx.writer.tree_to_string",
    "مكتبة_يجنور_اقرأ_يجنور_ملف": "diffctx.ignore.read_ignore_file",
    "مكتبة_يجنور_جلب_وهيتيليست_سبيك": "diffctx.ignore.get_whitelist_spec",
    "مكتبة_يجنور_جلب_يجنور_سبيكس": "diffctx.ignore.get_ignore_specs",
    "مكتبة_يجنور_شاولد_يجنور": "diffctx.ignore.should_ignore",
    "مكتبة_يجنور_هل_وهيتيليستيد": "diffctx.ignore.is_whitelisted",
}

DIFFCTX_CONSTS = {
    "مكتبة_تري_MAX_SAFE_FILE_SIZE": "diffctx.tree.MAX_SAFE_FILE_SIZE",
    "مكتبة_تري_بيناري_ديتيكتيون_عينة_SIZE": "diffctx.tree.BINARY_DETECTION_SAMPLE_SIZE",
    "مكتبة_كلي_افتراضي_MAX_FILE_BYTES": "diffctx.cli.DEFAULT_MAX_FILE_BYTES",
    "مكتبة_كلي_افتراضي_يجنوريس_HELP": "diffctx.cli.DEFAULT_IGNORES_HELP",
    "مكتبة_لوجير_باكاج_لوجير_NAME": "diffctx.logger.PACKAGE_LOGGER_NAME",
    "مكتبة_مكب_سيرفير_BUILD_LABEL": "diffctx.mcp.server.BUILD_LABEL",
    "مكتبة_مكب_فيتش_MAX_FETCH_IDS": "diffctx.mcp.fetch.MAX_FETCH_IDS",
    "مكتبة_مكب_لاونتش_BUILD_LABEL": "diffctx.mcp.launch.BUILD_LABEL",
    "مكتبة_يجنور_ديفكتكس_DIR_وهيتيليست": "diffctx.ignore.DIFFCTX_DIR_WHITELIST",
    "مكتبة_يجنور_ديفكتكس_DIR_يجنور": "diffctx.ignore.DIFFCTX_DIR_IGNORE",
    "مكتبة_يجنور_ديفكتكس_إعداد_DIR": "diffctx.ignore.DIFFCTX_CONFIG_DIR",
}

IMPORT_MODULES = ['diffctx', 'diffctx.cli', 'diffctx.clipboard', 'diffctx.ignore', 'diffctx.logger', 'diffctx.mcp.fetch', 'diffctx.mcp.launch', 'diffctx.mcp.legacy', 'diffctx.mcp.security', 'diffctx.mcp.server', 'diffctx.tokens', 'diffctx.tree', 'diffctx.writer']
IMPORT_CHECK = r"(?<![\w.])(?:diffctx)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DIFFCTX_HELP = [
    "# diffctx - مكتبة diffctx للغة APL",
]

_DIFFCTX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _diffctx_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DIFFCTX_CONSTS:
        return DIFFCTX_CONSTS[word]
    if word in DIFFCTX_FUNCS:
        return DIFFCTX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DIFFCTX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DIFFCTX_TOKEN.sub(_diffctx_replace, text)
