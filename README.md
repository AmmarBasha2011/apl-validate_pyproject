Last updated: 2026-12-05

# مكتبة validate_pyproject للغة APL

مكتبة validate_pyproject للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `validate_pyproject`.

## التثبيت

```
عمار مكتبة تحميل validate_pyproject
```

أو من داخل مشروعك:

```apl
استورد validate_pyproject
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `validate_pyproject`، فلازم تكون متسطبة:

```
pip install validate-pyproject
```

## الكلمات اللي بتضيفها

**101 عنصراً عربياً** (الدوال: 90، الثوابت: 11).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فاليدات_بيبروجيكت_ابي_حمّل` | `validate_pyproject.api.load` | دالة |
| `فاليدات_بيبروجيكت_ابي_حمّل_بويلتين_بلوجين` | `validate_pyproject.api.load_builtin_plugin` | دالة |
| `فاليدات_بيبروجيكت_ابي_ريف_هاندلير` | `validate_pyproject.api.RefHandler` | دالة |
| `فاليدات_بيبروجيكت_ابي_ستشيما_ريجيستري` | `validate_pyproject.api.SchemaRegistry` | دالة |
| `فاليدات_بيبروجيكت_ابي_فاليداتور` | `validate_pyproject.api.Validator` | دالة |
| `فاليدات_بيبروجيكت_ابي_كل_بلوجينس` | `validate_pyproject.api.AllPlugins` | دالة |
| `فاليدات_بيبروجيكت_بر_كومبيل_اكتب_مين` | `validate_pyproject.pre_compile.write_main` | دالة |
| `فاليدات_بيبروجيكت_بر_كومبيل_اكتب_نوتيك` | `validate_pyproject.pre_compile.write_notice` | دالة |
| `فاليدات_بيبروجيكت_بر_كومبيل_انسخ_فاستجسونستشيما_يكسيبتيونس` | `validate_pyproject.pre_compile.copy_fastjsonschema_exceptions` | دالة |
| `فاليدات_بيبروجيكت_بر_كومبيل_انسخ_مودول` | `validate_pyproject.pre_compile.copy_module` | دالة |
| `فاليدات_بيبروجيكت_بر_كومبيل_بر_كومبيل` | `validate_pyproject.pre_compile.pre_compile` | دالة |
| `فاليدات_بيبروجيكت_بر_كومبيل_حمّل_ليسينسيس` | `validate_pyproject.pre_compile.load_licenses` | دالة |
| `فاليدات_بيبروجيكت_بر_كومبيل_ريبلاك_نص` | `validate_pyproject.pre_compile.replace_text` | دالة |
| `فاليدات_بيبروجيكت_بر_كومبيل_كلي_JSON_قاموس` | `validate_pyproject.pre_compile.cli.JSON_dict` | دالة |
| `فاليدات_بيبروجيكت_بر_كومبيل_كلي_بارسير_سبيك` | `validate_pyproject.pre_compile.cli.parser_spec` | دالة |
| `فاليدات_بيبروجيكت_بر_كومبيل_كلي_شغّل` | `validate_pyproject.pre_compile.cli.run` | دالة |
| `فاليدات_بيبروجيكت_بر_كومبيل_كلي_كلي_بارامس` | `validate_pyproject.pre_compile.cli.CliParams` | دالة |
| `فاليدات_بيبروجيكت_بر_كومبيل_كلي_ينسور_قاموس` | `validate_pyproject.pre_compile.cli.ensure_dict` | دالة |
| `فاليدات_بيبروجيكت_بلوجينس_بلوجين_بروتوكول` | `validate_pyproject.plugins.PluginProtocol` | دالة |
| `فاليدات_بيبروجيكت_بلوجينس_بلوجين_غلاف` | `validate_pyproject.plugins.PluginWrapper` | دالة |
| `فاليدات_بيبروجيكت_بلوجينس_حمّل_فروم_مولتي_ينتري_بوينت` | `validate_pyproject.plugins.load_from_multi_entry_point` | دالة |
| `فاليدات_بيبروجيكت_بلوجينس_حمّل_فروم_ينتري_بوينت` | `validate_pyproject.plugins.load_from_entry_point` | دالة |
| `فاليدات_بيبروجيكت_بلوجينس_خطأ_لودينج_بلوجين` | `validate_pyproject.plugins.ErrorLoadingPlugin` | دالة |
| `فاليدات_بيبروجيكت_بلوجينس_ستوريد_بلوجين` | `validate_pyproject.plugins.StoredPlugin` | دالة |
| `فاليدات_بيبروجيكت_بلوجينس_قائمة_فروم_ينتري_بوينتس` | `validate_pyproject.plugins.list_from_entry_points` | دالة |
| `فاليدات_بيبروجيكت_بلوجينس_كرر_ينتري_بوينتس` | `validate_pyproject.plugins.iterate_entry_points` | دالة |
| `فاليدات_بيبروجيكت_خطأ_ريبورتينج_ديتيليد_يرورس` | `validate_pyproject.error_reporting.detailed_errors` | دالة |
| `فاليدات_بيبروجيكت_خطأ_ريبورتينج_فاليداتيون_خطأ` | `validate_pyproject.error_reporting.ValidationError` | دالة |
| `فاليدات_بيبروجيكت_ريبو_ريفيو_ريبو_ريفيو_تشيكس` | `validate_pyproject.repo_review.repo_review_checks` | دالة |
| `فاليدات_بيبروجيكت_ريبو_ريفيو_ريبو_ريفيو_فاميليس` | `validate_pyproject.repo_review.repo_review_families` | دالة |
| `فاليدات_بيبروجيكت_ريبو_ريفيو_فب01` | `validate_pyproject.repo_review.VPP001` | دالة |
| `فاليدات_بيبروجيكت_ريبو_ريفيو_فب01_تشيك` | `validate_pyproject.repo_review.VPP001.check` | دالة |
| `فاليدات_بيبروجيكت_ريموت_حمّل_ستور` | `validate_pyproject.remote.load_store` | دالة |
| `فاليدات_بيبروجيكت_ريموت_حمّل_فروم_وري` | `validate_pyproject.remote.load_from_uri` | دالة |
| `فاليدات_بيبروجيكت_ريموت_ريموت_بلوجين` | `validate_pyproject.remote.RemotePlugin` | دالة |
| `فاليدات_بيبروجيكت_ريموت_ريموت_بلوجين_فروم_نص` | `validate_pyproject.remote.RemotePlugin.from_str` | دالة |
| `فاليدات_بيبروجيكت_ريموت_ريموت_بلوجين_فروم_ورل` | `validate_pyproject.remote.RemotePlugin.from_url` | دالة |
| `فاليدات_بيبروجيكت_فورماتس_SPDX` | `validate_pyproject.formats.SPDX` | دالة |
| `فاليدات_بيبروجيكت_فورماتس_بيب_440` | `validate_pyproject.formats.pep440` | دالة |
| `فاليدات_بيبروجيكت_فورماتس_بيب_508` | `validate_pyproject.formats.pep508` | دالة |
| `فاليدات_بيبروجيكت_فورماتس_بيب_508_فيرسيونسبيك` | `validate_pyproject.formats.pep508_versionspec` | دالة |
| `فاليدات_بيبروجيكت_فورماتس_بيب_508_يدينتيفير` | `validate_pyproject.formats.pep508_identifier` | دالة |
| `فاليدات_بيبروجيكت_فورماتس_بيب_517_باكيند_ريفيرينك` | `validate_pyproject.formats.pep517_backend_reference` | دالة |
| `فاليدات_بيبروجيكت_فورماتس_بيب_561_ستوب_اسم` | `validate_pyproject.formats.pep561_stub_name` | دالة |
| `فاليدات_بيبروجيكت_فورماتس_بيثون_كواليفيد_يدينتيفير` | `validate_pyproject.formats.python_qualified_identifier` | دالة |
| `فاليدات_بيبروجيكت_فورماتس_بيثون_مودول_اسم` | `validate_pyproject.formats.python_module_name` | دالة |
| `فاليدات_بيبروجيكت_فورماتس_بيثون_مودول_اسم_ريلاكسيد` | `validate_pyproject.formats.python_module_name_relaxed` | دالة |
| `فاليدات_بيبروجيكت_فورماتس_بيثون_يدينتيفير` | `validate_pyproject.formats.python_identifier` | دالة |
| `فاليدات_بيبروجيكت_فورماتس_بيثون_ينتريبوينت_اسم` | `validate_pyproject.formats.python_entrypoint_name` | دالة |
| `فاليدات_بيبروجيكت_فورماتس_بيثون_ينتريبوينت_جمّع` | `validate_pyproject.formats.python_entrypoint_group` | دالة |
| `فاليدات_بيبروجيكت_فورماتس_بيثون_ينتريبوينت_ريفيرينك` | `validate_pyproject.formats.python_entrypoint_reference` | دالة |
| `فاليدات_بيبروجيكت_فورماتس_تروف_كلاسيفير` | `validate_pyproject.formats.trove_classifier` | دالة |
| `فاليدات_بيبروجيكت_فورماتس_صحيح` | `validate_pyproject.formats.int` | دالة |
| `فاليدات_بيبروجيكت_فورماتس_صحيح_16` | `validate_pyproject.formats.int16` | دالة |
| `فاليدات_بيبروجيكت_فورماتس_صحيح_32` | `validate_pyproject.formats.int32` | دالة |
| `فاليدات_بيبروجيكت_فورماتس_صحيح_64` | `validate_pyproject.formats.int64` | دالة |
| `فاليدات_بيبروجيكت_فورماتس_صحيح_8` | `validate_pyproject.formats.int8` | دالة |
| `فاليدات_بيبروجيكت_فورماتس_ورل` | `validate_pyproject.formats.url` | دالة |
| `فاليدات_بيبروجيكت_فورماتس_وينت` | `validate_pyproject.formats.uint` | دالة |
| `فاليدات_بيبروجيكت_فورماتس_وينت_16` | `validate_pyproject.formats.uint16` | دالة |
| `فاليدات_بيبروجيكت_فورماتس_وينت_32` | `validate_pyproject.formats.uint32` | دالة |
| `فاليدات_بيبروجيكت_فورماتس_وينت_64` | `validate_pyproject.formats.uint64` | دالة |
| `فاليدات_بيبروجيكت_فورماتس_وينت_8` | `validate_pyproject.formats.uint8` | دالة |
| `فاليدات_بيبروجيكت_فورماتس_يمبورت_اسم` | `validate_pyproject.formats.import_name` | دالة |
| `فاليدات_بيبروجيكت_فيندورينج_فيندوريفي` | `validate_pyproject.vendoring.vendorify` | دالة |
| `فاليدات_بيبروجيكت_فيندورينج_كلي_شغّل` | `validate_pyproject.vendoring.cli.run` | دالة |
| `فاليدات_بيبروجيكت_فيندورينج_كلي_مين` | `validate_pyproject.vendoring.cli.main` | دالة |
| `فاليدات_بيبروجيكت_كاتشينج_اس_ملف` | `validate_pyproject.caching.as_file` | دالة |
| `فاليدات_بيبروجيكت_كاتشينج_مسار_فور` | `validate_pyproject.caching.path_for` | دالة |
| `فاليدات_بيبروجيكت_كلي_بارس_ارجس` | `validate_pyproject.cli.parse_args` | دالة |
| `فاليدات_بيبروجيكت_كلي_بلوجينس_هيلب` | `validate_pyproject.cli.plugins_help` | دالة |
| `فاليدات_بيبروجيكت_كلي_سيتوب_تسجيل` | `validate_pyproject.cli.setup_logging` | دالة |
| `فاليدات_بيبروجيكت_كلي_سيليكت_بلوجينس` | `validate_pyproject.cli.select_plugins` | دالة |
| `فاليدات_بيبروجيكت_كلي_شغّل` | `validate_pyproject.cli.run` | دالة |
| `فاليدات_بيبروجيكت_كلي_فورماتير` | `validate_pyproject.cli.Formatter` | دالة |
| `فاليدات_بيبروجيكت_كلي_كريتيكال_تسجيل` | `validate_pyproject.cli.critical_logging` | دالة |
| `فاليدات_بيبروجيكت_كلي_كلي_بارامس` | `validate_pyproject.cli.CliParams` | دالة |
| `فاليدات_بيبروجيكت_كلي_يكسيبتيونس_2_يكسيت` | `validate_pyproject.cli.exceptions2exit` | دالة |
| `فاليدات_بيبروجيكت_هتب_افتح_ورل` | `validate_pyproject.http.open_url` | دالة |
| `فاليدات_بيبروجيكت_يرورس_URL_ميسينج_تول` | `validate_pyproject.errors.URLMissingTool` | دالة |
| `فاليدات_بيبروجيكت_يرورس_ستشيما_ميسينج_يد` | `validate_pyproject.errors.SchemaMissingId` | دالة |
| `فاليدات_بيبروجيكت_يرورس_ستشيما_ويث_دوبليكاتيد_يد` | `validate_pyproject.errors.SchemaWithDuplicatedId` | دالة |
| `فاليدات_بيبروجيكت_يرورس_ينفاليد_ستشيما_فيرسيون` | `validate_pyproject.errors.InvalidSchemaVersion` | دالة |
| `فاليدات_بيبروجيكت_يكسترا_فاليداتيونس_ريديفينينج_ستاتيك_فيلد_اس_ديناميك` | `validate_pyproject.extra_validations.RedefiningStaticFieldAsDynamic` | دالة |
| `فاليدات_بيبروجيكت_يكسترا_فاليداتيونس_فاليدات_بروجيكت_ديناميك` | `validate_pyproject.extra_validations.validate_project_dynamic` | دالة |
| `فاليدات_بيبروجيكت_يكسترا_فاليداتيونس_فاليدات_تضمين_ديبيندينسي` | `validate_pyproject.extra_validations.validate_include_dependency` | دالة |
| `فاليدات_بيبروجيكت_يكسترا_فاليداتيونس_فاليدات_يمبورت_اسم_يسويس` | `validate_pyproject.extra_validations.validate_import_name_issues` | دالة |
| `فاليدات_بيبروجيكت_يكسترا_فاليداتيونس_يمبورت_اسم_كوليسيون` | `validate_pyproject.extra_validations.ImportNameCollision` | دالة |
| `فاليدات_بيبروجيكت_يكسترا_فاليداتيونس_يمبورت_اسم_ميسينج` | `validate_pyproject.extra_validations.ImportNameMissing` | دالة |
| `فاليدات_بيبروجيكت_يكسترا_فاليداتيونس_ينكلوديد_ديبيندينسي_جمّع_موست_يكسيست` | `validate_pyproject.extra_validations.IncludedDependencyGroupMustExist` | دالة |
| `فاليدات_بيبروجيكت_ابي_TOP_LEVEL_ستشيما` | `validate_pyproject.api.TOP_LEVEL_SCHEMA` | ثابت |
| `فاليدات_بيبروجيكت_ابي_بروجيكت_TABLE_ستشيما` | `validate_pyproject.api.PROJECT_TABLE_SCHEMA` | ثابت |
| `فاليدات_بيبروجيكت_بر_كومبيل_TYPE_تشيكينج` | `validate_pyproject.pre_compile.TYPE_CHECKING` | ثابت |
| `فاليدات_بيبروجيكت_بر_كومبيل_كلي_TYPE_تشيكينج` | `validate_pyproject.pre_compile.cli.TYPE_CHECKING` | ثابت |
| `فاليدات_بيبروجيكت_فورماتس_بيب508_يدينتيفير_باتيرن` | `validate_pyproject.formats.PEP508_IDENTIFIER_PATTERN` | ثابت |
| `فاليدات_بيبروجيكت_فورماتس_ريكومينديد_ينتريبوينت_باتيرن` | `validate_pyproject.formats.RECOMMENDED_ENTRYPOINT_PATTERN` | ثابت |
| `فاليدات_بيبروجيكت_فورماتس_فيرسيون_باتيرن` | `validate_pyproject.formats.VERSION_PATTERN` | ثابت |
| `فاليدات_بيبروجيكت_فورماتس_ينتريبوينت_GROUP_باتيرن` | `validate_pyproject.formats.ENTRYPOINT_GROUP_PATTERN` | ثابت |
| `فاليدات_بيبروجيكت_فورماتس_ينتريبوينت_باتيرن` | `validate_pyproject.formats.ENTRYPOINT_PATTERN` | ثابت |
| `فاليدات_بيبروجيكت_كاتشينج_TYPE_تشيكينج` | `validate_pyproject.caching.TYPE_CHECKING` | ثابت |
| `فاليدات_بيبروجيكت_كلي_TYPE_تشيكينج` | `validate_pyproject.cli.TYPE_CHECKING` | ثابت |
