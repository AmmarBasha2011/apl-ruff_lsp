"""مولّد تلقائياً — مكتبة ruff_lsp لـ APL.

مكتبة ruff_lsp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ruff_lsp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RUFF_LSP_FUNCS = {
    "روف_لسب_سيتينجس_شغّل": "ruff_lsp.settings.Run",
    "روف_لسب_سيتينجس_فورمات": "ruff_lsp.settings.Format",
    "روف_لسب_سيتينجس_كود_اكتيون": "ruff_lsp.settings.CodeAction",
    "روف_لسب_سيتينجس_كود_اكتيونس": "ruff_lsp.settings.CodeActions",
    "روف_لسب_سيتينجس_لينت": "ruff_lsp.settings.Lint",
    "روف_لسب_سيتينجس_لينت_ارجس": "ruff_lsp.settings.lint_args",
    "روف_لسب_سيتينجس_لينت_شغّل": "ruff_lsp.settings.lint_run",
    "روف_لسب_سيتينجس_لينت_ينابل": "ruff_lsp.settings.lint_enable",
    "روف_لسب_سيتينجس_وركسباك_سيتينجس": "ruff_lsp.settings.WorkspaceSettings",
    "روف_لسب_سيتينجس_وسير_سيتينجس": "ruff_lsp.settings.UserSettings",
    "روف_لسب_وتيلس_اس_قائمة": "ruff_lsp.utils.as_list",
    "روف_لسب_وتيلس_سكريبتس": "ruff_lsp.utils.scripts",
    "روف_لسب_وتيلس_شغّل_نتيجة": "ruff_lsp.utils.RunResult",
    "روف_لسب_وتيلس_فيرسيون": "ruff_lsp.utils.version",
    "روف_لسب_وتيلس_نورماليز_مسار": "ruff_lsp.utils.normalize_path",
    "روف_لسب_وتيلس_هل_سام_مسار": "ruff_lsp.utils.is_same_path",
    "روف_لسب_وتيلس_هل_ستدليب_ملف": "ruff_lsp.utils.is_stdlib_file",
    "روف_لسب_وتيلس_هل_كورينت_ينتيربريتير": "ruff_lsp.utils.is_current_interpreter",
}

RUFF_LSP_CONSTS = {
}

IMPORT_MODULES = ['ruff_lsp', 'ruff_lsp.settings', 'ruff_lsp.utils']
IMPORT_CHECK = r"(?<![\w.])(?:ruff_lsp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RUFF_LSP_HELP = [
    "# ruff_lsp - مكتبة ruff_lsp للغة APL",
]

_RUFF_LSP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ruff_lsp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RUFF_LSP_CONSTS:
        return RUFF_LSP_CONSTS[word]
    if word in RUFF_LSP_FUNCS:
        return RUFF_LSP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RUFF_LSP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RUFF_LSP_TOKEN.sub(_ruff_lsp_replace, text)
