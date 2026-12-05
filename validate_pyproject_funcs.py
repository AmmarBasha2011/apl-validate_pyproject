"""مولّد تلقائياً — مكتبة validate_pyproject لـ APL.

مكتبة validate_pyproject للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية validate_pyproject، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VALIDATE_PYPROJECT_FUNCS = {
    "فاليدات_بيبروجيكت_ابي_حمّل": "validate_pyproject.api.load",
    "فاليدات_بيبروجيكت_ابي_حمّل_بويلتين_بلوجين": "validate_pyproject.api.load_builtin_plugin",
    "فاليدات_بيبروجيكت_ابي_ريف_هاندلير": "validate_pyproject.api.RefHandler",
    "فاليدات_بيبروجيكت_ابي_ستشيما_ريجيستري": "validate_pyproject.api.SchemaRegistry",
    "فاليدات_بيبروجيكت_ابي_فاليداتور": "validate_pyproject.api.Validator",
    "فاليدات_بيبروجيكت_ابي_كل_بلوجينس": "validate_pyproject.api.AllPlugins",
    "فاليدات_بيبروجيكت_بر_كومبيل_اكتب_مين": "validate_pyproject.pre_compile.write_main",
    "فاليدات_بيبروجيكت_بر_كومبيل_اكتب_نوتيك": "validate_pyproject.pre_compile.write_notice",
    "فاليدات_بيبروجيكت_بر_كومبيل_انسخ_فاستجسونستشيما_يكسيبتيونس": "validate_pyproject.pre_compile.copy_fastjsonschema_exceptions",
    "فاليدات_بيبروجيكت_بر_كومبيل_انسخ_مودول": "validate_pyproject.pre_compile.copy_module",
    "فاليدات_بيبروجيكت_بر_كومبيل_بر_كومبيل": "validate_pyproject.pre_compile.pre_compile",
    "فاليدات_بيبروجيكت_بر_كومبيل_حمّل_ليسينسيس": "validate_pyproject.pre_compile.load_licenses",
    "فاليدات_بيبروجيكت_بر_كومبيل_ريبلاك_نص": "validate_pyproject.pre_compile.replace_text",
    "فاليدات_بيبروجيكت_بر_كومبيل_كلي_JSON_قاموس": "validate_pyproject.pre_compile.cli.JSON_dict",
    "فاليدات_بيبروجيكت_بر_كومبيل_كلي_بارسير_سبيك": "validate_pyproject.pre_compile.cli.parser_spec",
    "فاليدات_بيبروجيكت_بر_كومبيل_كلي_شغّل": "validate_pyproject.pre_compile.cli.run",
    "فاليدات_بيبروجيكت_بر_كومبيل_كلي_كلي_بارامس": "validate_pyproject.pre_compile.cli.CliParams",
    "فاليدات_بيبروجيكت_بر_كومبيل_كلي_ينسور_قاموس": "validate_pyproject.pre_compile.cli.ensure_dict",
    "فاليدات_بيبروجيكت_بلوجينس_بلوجين_بروتوكول": "validate_pyproject.plugins.PluginProtocol",
    "فاليدات_بيبروجيكت_بلوجينس_بلوجين_غلاف": "validate_pyproject.plugins.PluginWrapper",
    "فاليدات_بيبروجيكت_بلوجينس_حمّل_فروم_مولتي_ينتري_بوينت": "validate_pyproject.plugins.load_from_multi_entry_point",
    "فاليدات_بيبروجيكت_بلوجينس_حمّل_فروم_ينتري_بوينت": "validate_pyproject.plugins.load_from_entry_point",
    "فاليدات_بيبروجيكت_بلوجينس_خطأ_لودينج_بلوجين": "validate_pyproject.plugins.ErrorLoadingPlugin",
    "فاليدات_بيبروجيكت_بلوجينس_ستوريد_بلوجين": "validate_pyproject.plugins.StoredPlugin",
    "فاليدات_بيبروجيكت_بلوجينس_قائمة_فروم_ينتري_بوينتس": "validate_pyproject.plugins.list_from_entry_points",
    "فاليدات_بيبروجيكت_بلوجينس_كرر_ينتري_بوينتس": "validate_pyproject.plugins.iterate_entry_points",
    "فاليدات_بيبروجيكت_خطأ_ريبورتينج_ديتيليد_يرورس": "validate_pyproject.error_reporting.detailed_errors",
    "فاليدات_بيبروجيكت_خطأ_ريبورتينج_فاليداتيون_خطأ": "validate_pyproject.error_reporting.ValidationError",
    "فاليدات_بيبروجيكت_ريبو_ريفيو_ريبو_ريفيو_تشيكس": "validate_pyproject.repo_review.repo_review_checks",
    "فاليدات_بيبروجيكت_ريبو_ريفيو_ريبو_ريفيو_فاميليس": "validate_pyproject.repo_review.repo_review_families",
    "فاليدات_بيبروجيكت_ريبو_ريفيو_فب01": "validate_pyproject.repo_review.VPP001",
    "فاليدات_بيبروجيكت_ريبو_ريفيو_فب01_تشيك": "validate_pyproject.repo_review.VPP001.check",
    "فاليدات_بيبروجيكت_ريموت_حمّل_ستور": "validate_pyproject.remote.load_store",
    "فاليدات_بيبروجيكت_ريموت_حمّل_فروم_وري": "validate_pyproject.remote.load_from_uri",
    "فاليدات_بيبروجيكت_ريموت_ريموت_بلوجين": "validate_pyproject.remote.RemotePlugin",
    "فاليدات_بيبروجيكت_ريموت_ريموت_بلوجين_فروم_نص": "validate_pyproject.remote.RemotePlugin.from_str",
    "فاليدات_بيبروجيكت_ريموت_ريموت_بلوجين_فروم_ورل": "validate_pyproject.remote.RemotePlugin.from_url",
    "فاليدات_بيبروجيكت_فورماتس_SPDX": "validate_pyproject.formats.SPDX",
    "فاليدات_بيبروجيكت_فورماتس_بيب_440": "validate_pyproject.formats.pep440",
    "فاليدات_بيبروجيكت_فورماتس_بيب_508": "validate_pyproject.formats.pep508",
    "فاليدات_بيبروجيكت_فورماتس_بيب_508_فيرسيونسبيك": "validate_pyproject.formats.pep508_versionspec",
    "فاليدات_بيبروجيكت_فورماتس_بيب_508_يدينتيفير": "validate_pyproject.formats.pep508_identifier",
    "فاليدات_بيبروجيكت_فورماتس_بيب_517_باكيند_ريفيرينك": "validate_pyproject.formats.pep517_backend_reference",
    "فاليدات_بيبروجيكت_فورماتس_بيب_561_ستوب_اسم": "validate_pyproject.formats.pep561_stub_name",
    "فاليدات_بيبروجيكت_فورماتس_بيثون_كواليفيد_يدينتيفير": "validate_pyproject.formats.python_qualified_identifier",
    "فاليدات_بيبروجيكت_فورماتس_بيثون_مودول_اسم": "validate_pyproject.formats.python_module_name",
    "فاليدات_بيبروجيكت_فورماتس_بيثون_مودول_اسم_ريلاكسيد": "validate_pyproject.formats.python_module_name_relaxed",
    "فاليدات_بيبروجيكت_فورماتس_بيثون_يدينتيفير": "validate_pyproject.formats.python_identifier",
    "فاليدات_بيبروجيكت_فورماتس_بيثون_ينتريبوينت_اسم": "validate_pyproject.formats.python_entrypoint_name",
    "فاليدات_بيبروجيكت_فورماتس_بيثون_ينتريبوينت_جمّع": "validate_pyproject.formats.python_entrypoint_group",
    "فاليدات_بيبروجيكت_فورماتس_بيثون_ينتريبوينت_ريفيرينك": "validate_pyproject.formats.python_entrypoint_reference",
    "فاليدات_بيبروجيكت_فورماتس_تروف_كلاسيفير": "validate_pyproject.formats.trove_classifier",
    "فاليدات_بيبروجيكت_فورماتس_صحيح": "validate_pyproject.formats.int",
    "فاليدات_بيبروجيكت_فورماتس_صحيح_16": "validate_pyproject.formats.int16",
    "فاليدات_بيبروجيكت_فورماتس_صحيح_32": "validate_pyproject.formats.int32",
    "فاليدات_بيبروجيكت_فورماتس_صحيح_64": "validate_pyproject.formats.int64",
    "فاليدات_بيبروجيكت_فورماتس_صحيح_8": "validate_pyproject.formats.int8",
    "فاليدات_بيبروجيكت_فورماتس_ورل": "validate_pyproject.formats.url",
    "فاليدات_بيبروجيكت_فورماتس_وينت": "validate_pyproject.formats.uint",
    "فاليدات_بيبروجيكت_فورماتس_وينت_16": "validate_pyproject.formats.uint16",
    "فاليدات_بيبروجيكت_فورماتس_وينت_32": "validate_pyproject.formats.uint32",
    "فاليدات_بيبروجيكت_فورماتس_وينت_64": "validate_pyproject.formats.uint64",
    "فاليدات_بيبروجيكت_فورماتس_وينت_8": "validate_pyproject.formats.uint8",
    "فاليدات_بيبروجيكت_فورماتس_يمبورت_اسم": "validate_pyproject.formats.import_name",
    "فاليدات_بيبروجيكت_فيندورينج_فيندوريفي": "validate_pyproject.vendoring.vendorify",
    "فاليدات_بيبروجيكت_فيندورينج_كلي_شغّل": "validate_pyproject.vendoring.cli.run",
    "فاليدات_بيبروجيكت_فيندورينج_كلي_مين": "validate_pyproject.vendoring.cli.main",
    "فاليدات_بيبروجيكت_كاتشينج_اس_ملف": "validate_pyproject.caching.as_file",
    "فاليدات_بيبروجيكت_كاتشينج_مسار_فور": "validate_pyproject.caching.path_for",
    "فاليدات_بيبروجيكت_كلي_بارس_ارجس": "validate_pyproject.cli.parse_args",
    "فاليدات_بيبروجيكت_كلي_بلوجينس_هيلب": "validate_pyproject.cli.plugins_help",
    "فاليدات_بيبروجيكت_كلي_سيتوب_تسجيل": "validate_pyproject.cli.setup_logging",
    "فاليدات_بيبروجيكت_كلي_سيليكت_بلوجينس": "validate_pyproject.cli.select_plugins",
    "فاليدات_بيبروجيكت_كلي_شغّل": "validate_pyproject.cli.run",
    "فاليدات_بيبروجيكت_كلي_فورماتير": "validate_pyproject.cli.Formatter",
    "فاليدات_بيبروجيكت_كلي_كريتيكال_تسجيل": "validate_pyproject.cli.critical_logging",
    "فاليدات_بيبروجيكت_كلي_كلي_بارامس": "validate_pyproject.cli.CliParams",
    "فاليدات_بيبروجيكت_كلي_يكسيبتيونس_2_يكسيت": "validate_pyproject.cli.exceptions2exit",
    "فاليدات_بيبروجيكت_هتب_افتح_ورل": "validate_pyproject.http.open_url",
    "فاليدات_بيبروجيكت_يرورس_URL_ميسينج_تول": "validate_pyproject.errors.URLMissingTool",
    "فاليدات_بيبروجيكت_يرورس_ستشيما_ميسينج_يد": "validate_pyproject.errors.SchemaMissingId",
    "فاليدات_بيبروجيكت_يرورس_ستشيما_ويث_دوبليكاتيد_يد": "validate_pyproject.errors.SchemaWithDuplicatedId",
    "فاليدات_بيبروجيكت_يرورس_ينفاليد_ستشيما_فيرسيون": "validate_pyproject.errors.InvalidSchemaVersion",
    "فاليدات_بيبروجيكت_يكسترا_فاليداتيونس_ريديفينينج_ستاتيك_فيلد_اس_ديناميك": "validate_pyproject.extra_validations.RedefiningStaticFieldAsDynamic",
    "فاليدات_بيبروجيكت_يكسترا_فاليداتيونس_فاليدات_بروجيكت_ديناميك": "validate_pyproject.extra_validations.validate_project_dynamic",
    "فاليدات_بيبروجيكت_يكسترا_فاليداتيونس_فاليدات_تضمين_ديبيندينسي": "validate_pyproject.extra_validations.validate_include_dependency",
    "فاليدات_بيبروجيكت_يكسترا_فاليداتيونس_فاليدات_يمبورت_اسم_يسويس": "validate_pyproject.extra_validations.validate_import_name_issues",
    "فاليدات_بيبروجيكت_يكسترا_فاليداتيونس_يمبورت_اسم_كوليسيون": "validate_pyproject.extra_validations.ImportNameCollision",
    "فاليدات_بيبروجيكت_يكسترا_فاليداتيونس_يمبورت_اسم_ميسينج": "validate_pyproject.extra_validations.ImportNameMissing",
    "فاليدات_بيبروجيكت_يكسترا_فاليداتيونس_ينكلوديد_ديبيندينسي_جمّع_موست_يكسيست": "validate_pyproject.extra_validations.IncludedDependencyGroupMustExist",
}

VALIDATE_PYPROJECT_CONSTS = {
    "فاليدات_بيبروجيكت_ابي_TOP_LEVEL_ستشيما": "validate_pyproject.api.TOP_LEVEL_SCHEMA",
    "فاليدات_بيبروجيكت_ابي_بروجيكت_TABLE_ستشيما": "validate_pyproject.api.PROJECT_TABLE_SCHEMA",
    "فاليدات_بيبروجيكت_بر_كومبيل_TYPE_تشيكينج": "validate_pyproject.pre_compile.TYPE_CHECKING",
    "فاليدات_بيبروجيكت_بر_كومبيل_كلي_TYPE_تشيكينج": "validate_pyproject.pre_compile.cli.TYPE_CHECKING",
    "فاليدات_بيبروجيكت_فورماتس_بيب508_يدينتيفير_باتيرن": "validate_pyproject.formats.PEP508_IDENTIFIER_PATTERN",
    "فاليدات_بيبروجيكت_فورماتس_ريكومينديد_ينتريبوينت_باتيرن": "validate_pyproject.formats.RECOMMENDED_ENTRYPOINT_PATTERN",
    "فاليدات_بيبروجيكت_فورماتس_فيرسيون_باتيرن": "validate_pyproject.formats.VERSION_PATTERN",
    "فاليدات_بيبروجيكت_فورماتس_ينتريبوينت_GROUP_باتيرن": "validate_pyproject.formats.ENTRYPOINT_GROUP_PATTERN",
    "فاليدات_بيبروجيكت_فورماتس_ينتريبوينت_باتيرن": "validate_pyproject.formats.ENTRYPOINT_PATTERN",
    "فاليدات_بيبروجيكت_كاتشينج_TYPE_تشيكينج": "validate_pyproject.caching.TYPE_CHECKING",
    "فاليدات_بيبروجيكت_كلي_TYPE_تشيكينج": "validate_pyproject.cli.TYPE_CHECKING",
}

IMPORT_MODULES = ['validate_pyproject', 'validate_pyproject.api', 'validate_pyproject.caching', 'validate_pyproject.cli', 'validate_pyproject.error_reporting', 'validate_pyproject.errors', 'validate_pyproject.extra_validations', 'validate_pyproject.formats', 'validate_pyproject.http', 'validate_pyproject.plugins', 'validate_pyproject.pre_compile', 'validate_pyproject.pre_compile.cli', 'validate_pyproject.remote', 'validate_pyproject.repo_review', 'validate_pyproject.vendoring', 'validate_pyproject.vendoring.cli']
IMPORT_CHECK = r"(?<![\w.])(?:validate_pyproject)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VALIDATE_PYPROJECT_HELP = [
    "# validate_pyproject - مكتبة validate_pyproject للغة APL",
]

_VALIDATE_PYPROJECT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _validate_pyproject_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VALIDATE_PYPROJECT_CONSTS:
        return VALIDATE_PYPROJECT_CONSTS[word]
    if word in VALIDATE_PYPROJECT_FUNCS:
        return VALIDATE_PYPROJECT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VALIDATE_PYPROJECT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VALIDATE_PYPROJECT_TOKEN.sub(_validate_pyproject_replace, text)
