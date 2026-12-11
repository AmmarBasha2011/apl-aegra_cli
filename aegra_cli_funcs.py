"""مولّد تلقائياً — مكتبة aegra_cli لـ APL.

مكتبة aegra_cli للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aegra_cli، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AEGRA_CLI_FUNCS = {
    "ايجرا_كلي_تيمبلاتيس_جلب_تيمبلات_تشويسيس": "aegra_cli.templates.get_template_choices",
    "ايجرا_كلي_تيمبلاتيس_جلب_دوكير_كومبوس": "aegra_cli.templates.get_docker_compose",
    "ايجرا_كلي_تيمبلاتيس_جلب_دوكيرفيل": "aegra_cli.templates.get_dockerfile",
    "ايجرا_كلي_تيمبلاتيس_حمّل_تيمبلات_مانيفيست": "aegra_cli.templates.load_template_manifest",
    "ايجرا_كلي_تيمبلاتيس_حمّل_شاريد_ملف": "aegra_cli.templates.load_shared_file",
    "ايجرا_كلي_تيمبلاتيس_ريندير_تيمبلات_ملف": "aegra_cli.templates.render_template_file",
    "ايجرا_كلي_تيمبلاتيس_ريندير_شاريد_تيمبلات_ملف": "aegra_cli.templates.render_shared_template_file",
    "ايجرا_كلي_تيمبلاتيس_ريندير_ينف_يكسامبل": "aegra_cli.templates.render_env_example",
    "ايجرا_كلي_تيمبلاتيس_سلوجيفي": "aegra_cli.templates.slugify",
    "ايجرا_كلي_كلي_جد_إعداد_ملف": "aegra_cli.cli.find_config_file",
    "ايجرا_كلي_كلي_جلب_بروجيكت_سلوج": "aegra_cli.cli.get_project_slug",
    "ايجرا_كلي_كلي_مين": "aegra_cli.cli.main",
    "ايجرا_كلي_كلي_ينسور_دوكير_فيليس": "aegra_cli.cli.ensure_docker_files",
    "ايجرا_كلي_وتيلس_دوكير_بدء_بوستجريس_كونتينير": "aegra_cli.utils.docker.start_postgres_container",
    "ايجرا_كلي_وتيلس_دوكير_تري_بدء_دوكير": "aegra_cli.utils.docker.try_start_docker",
    "ايجرا_كلي_وتيلس_دوكير_جد_كومبوس_ملف": "aegra_cli.utils.docker.find_compose_file",
    "ايجرا_كلي_وتيلس_دوكير_جلب_دوكير_بدء_ينستروكتيونس": "aegra_cli.utils.docker.get_docker_start_instructions",
    "ايجرا_كلي_وتيلس_دوكير_هل_بوستجريس_كونتينير_رونينج": "aegra_cli.utils.docker.is_postgres_container_running",
    "ايجرا_كلي_وتيلس_دوكير_هل_دوكير_رونينج": "aegra_cli.utils.docker.is_docker_running",
    "ايجرا_كلي_وتيلس_دوكير_هل_دوكير_ينستاليد": "aegra_cli.utils.docker.is_docker_installed",
    "ايجرا_كلي_وتيلس_دوكير_ينسور_بوستجريس_رونينج": "aegra_cli.utils.docker.ensure_postgres_running",
    "ايجرا_كلي_ينف_حمّل_ينف_ملف": "aegra_cli.env.load_env_file",
}

AEGRA_CLI_CONSTS = {
}

IMPORT_MODULES = ['aegra_cli', 'aegra_cli.cli', 'aegra_cli.env', 'aegra_cli.templates', 'aegra_cli.utils.docker']
IMPORT_CHECK = r"(?<![\w.])(?:aegra_cli)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AEGRA_CLI_HELP = [
    "# aegra_cli - مكتبة aegra_cli للغة APL",
]

_AEGRA_CLI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aegra_cli_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AEGRA_CLI_CONSTS:
        return AEGRA_CLI_CONSTS[word]
    if word in AEGRA_CLI_FUNCS:
        return AEGRA_CLI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AEGRA_CLI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AEGRA_CLI_TOKEN.sub(_aegra_cli_replace, text)
