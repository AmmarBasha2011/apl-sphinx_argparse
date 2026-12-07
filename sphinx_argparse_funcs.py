"""مولّد تلقائياً — مكتبة sphinx_argparse لـ APL.

مكتبة sphinxarg للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sphinxarg، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SPHINX_ARGPARSE_FUNCS = {
    "سفينكسارج_بارسير_بارس_بارسير": "sphinxarg.parser.parse_parser",
    "سفينكسارج_بارسير_بارسير_نافيجات": "sphinxarg.parser.parser_navigate",
    "سفينكسارج_بارسير_نافيجاتيون_استثناء": "sphinxarg.parser.NavigationException",
    "سفينكسارج_وتيلس_تارجيت_إلى_انتشور_يد": "sphinxarg.utils.target_to_anchor_id",
    "سفينكسارج_وتيلس_كوماند_بوس_ارجس": "sphinxarg.utils.command_pos_args",
    "سفينكسارج_يكست_ارج_بارس_دومين": "sphinxarg.ext.ArgParseDomain",
    "سفينكسارج_يكست_ارج_بارس_دومين_أضف_ارجبارس_كوماند": "sphinxarg.ext.ArgParseDomain.add_argparse_command",
    "سفينكسارج_يكست_ارج_بارس_دومين_امسح_دوك": "sphinxarg.ext.ArgParseDomain.clear_doc",
    "سفينكسارج_يكست_ارج_بارس_دومين_جلب_وبجيكتس": "sphinxarg.ext.ArgParseDomain.get_objects",
    "سفينكسارج_يكست_ارج_بارس_دومين_ريسولف_كسريف": "sphinxarg.ext.ArgParseDomain.resolve_xref",
    "سفينكسارج_يكست_ارج_بارس_دومين_ميرج_دومينداتا": "sphinxarg.ext.ArgParseDomain.merge_domaindata",
    "سفينكسارج_يكست_ارج_بارس_ديريكتيف": "sphinxarg.ext.ArgParseDirective",
    "سفينكسارج_يكست_ارج_بارس_ديريكتيف_شغّل": "sphinxarg.ext.ArgParseDirective.run",
    "سفينكسارج_يكست_برينت_اكتيون_جراوبس": "sphinxarg.ext.print_action_groups",
    "سفينكسارج_يكست_برينت_سوبكوماندس": "sphinxarg.ext.print_subcommands",
    "سفينكسارج_يكست_ريندير_قائمة": "sphinxarg.ext.render_list",
    "سفينكسارج_يكست_سيتوب": "sphinxarg.ext.setup",
    "سفينكسارج_يكست_طبّق_نيستيد_ديفينيتيونس": "sphinxarg.ext.map_nested_definitions",
    "سفينكسارج_يكست_كوماندس_حسب_جمّع_فهرس": "sphinxarg.ext.CommandsByGroupIndex",
    "سفينكسارج_يكست_كوماندس_حسب_جمّع_فهرس_جينيرات": "sphinxarg.ext.CommandsByGroupIndex.generate",
    "سفينكسارج_يكست_كوماندس_فهرس": "sphinxarg.ext.CommandsIndex",
    "سفينكسارج_يكست_كوماندس_فهرس_جينيرات": "sphinxarg.ext.CommandsIndex.generate",
    "سفينكسارج_يكست_كونفيجور_يكست": "sphinxarg.ext.configure_ext",
    "سفينكسارج_يكست_ينسور_فريد_يدس": "sphinxarg.ext.ensure_unique_ids",
}

SPHINX_ARGPARSE_CONSTS = {
    "سفينكسارج_يكست_TYPE_تشيكينج": "sphinxarg.ext.TYPE_CHECKING",
}

IMPORT_MODULES = ['sphinxarg', 'sphinxarg.ext', 'sphinxarg.parser', 'sphinxarg.utils']
IMPORT_CHECK = r"(?<![\w.])(?:sphinxarg)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SPHINX_ARGPARSE_HELP = [
    "# sphinx_argparse - مكتبة sphinxarg للغة APL",
]

_SPHINX_ARGPARSE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sphinx_argparse_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SPHINX_ARGPARSE_CONSTS:
        return SPHINX_ARGPARSE_CONSTS[word]
    if word in SPHINX_ARGPARSE_FUNCS:
        return SPHINX_ARGPARSE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SPHINX_ARGPARSE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SPHINX_ARGPARSE_TOKEN.sub(_sphinx_argparse_replace, text)
