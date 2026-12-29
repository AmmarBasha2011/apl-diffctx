Last updated: 2026-12-23

# مكتبة diffctx للغة APL

مكتبة diffctx للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `diffctx`.

## التثبيت

```
عمار مكتبة تحميل diffctx
```

أو من داخل مشروعك:

```apl
استورد diffctx
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `diffctx`، فلازم تكون متسطبة:

```
pip install diffctx
```

## الكلمات اللي بتضيفها

**63 عنصراً عربياً** (الدوال: 52، الثوابت: 11).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مكتبة_إلى_جسون` | `diffctx.to_json` | دالة |
| `مكتبة_إلى_ماركدون` | `diffctx.to_markdown` | دالة |
| `مكتبة_إلى_نص` | `diffctx.to_text` | دالة |
| `مكتبة_إلى_يامل` | `diffctx.to_yaml` | دالة |
| `مكتبة_تري_برينتابل` | `diffctx.tree.printable` | دالة |
| `مكتبة_تري_بويلد_تري` | `diffctx.tree.build_tree` | دالة |
| `مكتبة_تري_تري_بويلد_كونتيكست` | `diffctx.tree.TreeBuildContext` | دالة |
| `مكتبة_تري_تري_بويلد_كونتيكست_هل_اوتبوت_ملف` | `diffctx.tree.TreeBuildContext.is_output_file` | دالة |
| `مكتبة_تري_ريداكتيون_إجمالي` | `diffctx.tree.redaction_total` | دالة |
| `مكتبة_تري_ضبط_ملف_كونتينت` | `diffctx.tree.set_file_content` | دالة |
| `مكتبة_توكينس_برينت_توكين_سوماري` | `diffctx.tokens.print_token_summary` | دالة |
| `مكتبة_توكينس_توكين_عدد_نتيجة` | `diffctx.tokens.TokenCountResult` | دالة |
| `مكتبة_توكينس_عدد_توكينس` | `diffctx.tokens.count_tokens` | دالة |
| `مكتبة_طبّق_ديريكتوري` | `diffctx.map_directory` | دالة |
| `مكتبة_كلي_بارس_ارجس` | `diffctx.cli.parse_args` | دالة |
| `مكتبة_كلي_بارسيد_ارجس` | `diffctx.cli.ParsedArgs` | دالة |
| `مكتبة_كلي_جراف_ارجس` | `diffctx.cli.GraphArgs` | دالة |
| `مكتبة_كلي_مين` | `diffctx.cli.main` | دالة |
| `مكتبة_كليبورد_انسخ_إلى_كليبورد` | `diffctx.clipboard.copy_to_clipboard` | دالة |
| `مكتبة_كليبورد_ديتيكت_كليبورد_كوماند` | `diffctx.clipboard.detect_clipboard_command` | دالة |
| `مكتبة_كليبورد_كليبورد_افيلابل` | `diffctx.clipboard.clipboard_available` | دالة |
| `مكتبة_كليبورد_كليبورد_خطأ` | `diffctx.clipboard.ClipboardError` | دالة |
| `مكتبة_لوجير_سيتوب_تسجيل` | `diffctx.logger.setup_logging` | دالة |
| `مكتبة_مكب_سيرفير_ديفكتكس_كونتيكست` | `diffctx.mcp.server.diffctx_context` | دالة |
| `مكتبة_مكب_سيرفير_ريبورتس_ريفوسالس` | `diffctx.mcp.server.reports_refusals` | دالة |
| `مكتبة_مكب_سيرفير_ريجيستير_ليجاسي_تولس` | `diffctx.mcp.server.register_legacy_tools` | دالة |
| `مكتبة_مكب_سيرفير_شغّل_سيرفير` | `diffctx.mcp.server.run_server` | دالة |
| `مكتبة_مكب_سيكوريتي_فاليدات_دير_مسار` | `diffctx.mcp.security.validate_dir_path` | دالة |
| `مكتبة_مكب_سيكوريتي_فاليدات_ريبو_مسار` | `diffctx.mcp.security.validate_repo_path` | دالة |
| `مكتبة_مكب_سيكوريتي_فاليدات_سكوب` | `diffctx.mcp.security.validate_scope` | دالة |
| `مكتبة_مكب_فيتش_بارس_فراجمينت_يد` | `diffctx.mcp.fetch.parse_fragment_id` | دالة |
| `مكتبة_مكب_فيتش_فراجمينت_ريف` | `diffctx.mcp.fetch.FragmentRef` | دالة |
| `مكتبة_مكب_فيتش_فيتش_فراجمينتس` | `diffctx.mcp.fetch.fetch_fragments` | دالة |
| `مكتبة_مكب_فيتش_فيتش_نتيجة` | `diffctx.mcp.fetch.FetchResult` | دالة |
| `مكتبة_مكب_فيتش_فيتش_نتيجة_2` | `diffctx.mcp.fetch.fetch_result` | دالة |
| `مكتبة_مكب_فيتش_نهاية_ريفيسيون` | `diffctx.mcp.fetch.end_revision` | دالة |
| `مكتبة_مكب_فيتش_ويثهيلد_ضبط` | `diffctx.mcp.fetch.withheld_set` | دالة |
| `مكتبة_مكب_لاونتش_مين` | `diffctx.mcp.launch.main` | دالة |
| `مكتبة_مكب_ليجاسي_جلب_تري_طبّق` | `diffctx.mcp.legacy.get_tree_map` | دالة |
| `مكتبة_مكب_ليجاسي_جلب_ملف_كونتيكست` | `diffctx.mcp.legacy.get_file_context` | دالة |
| `مكتبة_مكب_ليجاسي_ريجيستير` | `diffctx.mcp.legacy.register` | دالة |
| `مكتبة_وريتير_اكتب_تري_جسون` | `diffctx.writer.write_tree_json` | دالة |
| `مكتبة_وريتير_اكتب_تري_ماركدون` | `diffctx.writer.write_tree_markdown` | دالة |
| `مكتبة_وريتير_اكتب_تري_نص` | `diffctx.writer.write_tree_text` | دالة |
| `مكتبة_وريتير_اكتب_تري_يامل` | `diffctx.writer.write_tree_yaml` | دالة |
| `مكتبة_وريتير_اكتب_نص_إلى_ملف` | `diffctx.writer.write_string_to_file` | دالة |
| `مكتبة_وريتير_تري_إلى_نص` | `diffctx.writer.tree_to_string` | دالة |
| `مكتبة_يجنور_اقرأ_يجنور_ملف` | `diffctx.ignore.read_ignore_file` | دالة |
| `مكتبة_يجنور_جلب_وهيتيليست_سبيك` | `diffctx.ignore.get_whitelist_spec` | دالة |
| `مكتبة_يجنور_جلب_يجنور_سبيكس` | `diffctx.ignore.get_ignore_specs` | دالة |
| `مكتبة_يجنور_شاولد_يجنور` | `diffctx.ignore.should_ignore` | دالة |
| `مكتبة_يجنور_هل_وهيتيليستيد` | `diffctx.ignore.is_whitelisted` | دالة |
| `مكتبة_تري_MAX_SAFE_FILE_SIZE` | `diffctx.tree.MAX_SAFE_FILE_SIZE` | ثابت |
| `مكتبة_تري_بيناري_ديتيكتيون_عينة_SIZE` | `diffctx.tree.BINARY_DETECTION_SAMPLE_SIZE` | ثابت |
| `مكتبة_كلي_افتراضي_MAX_FILE_BYTES` | `diffctx.cli.DEFAULT_MAX_FILE_BYTES` | ثابت |
| `مكتبة_كلي_افتراضي_يجنوريس_HELP` | `diffctx.cli.DEFAULT_IGNORES_HELP` | ثابت |
| `مكتبة_لوجير_باكاج_لوجير_NAME` | `diffctx.logger.PACKAGE_LOGGER_NAME` | ثابت |
| `مكتبة_مكب_سيرفير_BUILD_LABEL` | `diffctx.mcp.server.BUILD_LABEL` | ثابت |
| `مكتبة_مكب_فيتش_MAX_FETCH_IDS` | `diffctx.mcp.fetch.MAX_FETCH_IDS` | ثابت |
| `مكتبة_مكب_لاونتش_BUILD_LABEL` | `diffctx.mcp.launch.BUILD_LABEL` | ثابت |
| `مكتبة_يجنور_ديفكتكس_DIR_وهيتيليست` | `diffctx.ignore.DIFFCTX_DIR_WHITELIST` | ثابت |
| `مكتبة_يجنور_ديفكتكس_DIR_يجنور` | `diffctx.ignore.DIFFCTX_DIR_IGNORE` | ثابت |
| `مكتبة_يجنور_ديفكتكس_إعداد_DIR` | `diffctx.ignore.DIFFCTX_CONFIG_DIR` | ثابت |
