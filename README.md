Last updated: 2026-12-11

# مكتبة aegra_cli للغة APL

مكتبة aegra_cli للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `aegra_cli`.

## التثبيت

```
عمار مكتبة تحميل aegra_cli
```

أو من داخل مشروعك:

```apl
استورد aegra_cli
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `aegra_cli`، فلازم تكون متسطبة:

```
pip install aegra-cli
```

## الكلمات اللي بتضيفها

**22 عنصراً عربياً** (الدوال: 22، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ايجرا_كلي_تيمبلاتيس_جلب_تيمبلات_تشويسيس` | `aegra_cli.templates.get_template_choices` | دالة |
| `ايجرا_كلي_تيمبلاتيس_جلب_دوكير_كومبوس` | `aegra_cli.templates.get_docker_compose` | دالة |
| `ايجرا_كلي_تيمبلاتيس_جلب_دوكيرفيل` | `aegra_cli.templates.get_dockerfile` | دالة |
| `ايجرا_كلي_تيمبلاتيس_حمّل_تيمبلات_مانيفيست` | `aegra_cli.templates.load_template_manifest` | دالة |
| `ايجرا_كلي_تيمبلاتيس_حمّل_شاريد_ملف` | `aegra_cli.templates.load_shared_file` | دالة |
| `ايجرا_كلي_تيمبلاتيس_ريندير_تيمبلات_ملف` | `aegra_cli.templates.render_template_file` | دالة |
| `ايجرا_كلي_تيمبلاتيس_ريندير_شاريد_تيمبلات_ملف` | `aegra_cli.templates.render_shared_template_file` | دالة |
| `ايجرا_كلي_تيمبلاتيس_ريندير_ينف_يكسامبل` | `aegra_cli.templates.render_env_example` | دالة |
| `ايجرا_كلي_تيمبلاتيس_سلوجيفي` | `aegra_cli.templates.slugify` | دالة |
| `ايجرا_كلي_كلي_جد_إعداد_ملف` | `aegra_cli.cli.find_config_file` | دالة |
| `ايجرا_كلي_كلي_جلب_بروجيكت_سلوج` | `aegra_cli.cli.get_project_slug` | دالة |
| `ايجرا_كلي_كلي_مين` | `aegra_cli.cli.main` | دالة |
| `ايجرا_كلي_كلي_ينسور_دوكير_فيليس` | `aegra_cli.cli.ensure_docker_files` | دالة |
| `ايجرا_كلي_وتيلس_دوكير_بدء_بوستجريس_كونتينير` | `aegra_cli.utils.docker.start_postgres_container` | دالة |
| `ايجرا_كلي_وتيلس_دوكير_تري_بدء_دوكير` | `aegra_cli.utils.docker.try_start_docker` | دالة |
| `ايجرا_كلي_وتيلس_دوكير_جد_كومبوس_ملف` | `aegra_cli.utils.docker.find_compose_file` | دالة |
| `ايجرا_كلي_وتيلس_دوكير_جلب_دوكير_بدء_ينستروكتيونس` | `aegra_cli.utils.docker.get_docker_start_instructions` | دالة |
| `ايجرا_كلي_وتيلس_دوكير_هل_بوستجريس_كونتينير_رونينج` | `aegra_cli.utils.docker.is_postgres_container_running` | دالة |
| `ايجرا_كلي_وتيلس_دوكير_هل_دوكير_رونينج` | `aegra_cli.utils.docker.is_docker_running` | دالة |
| `ايجرا_كلي_وتيلس_دوكير_هل_دوكير_ينستاليد` | `aegra_cli.utils.docker.is_docker_installed` | دالة |
| `ايجرا_كلي_وتيلس_دوكير_ينسور_بوستجريس_رونينج` | `aegra_cli.utils.docker.ensure_postgres_running` | دالة |
| `ايجرا_كلي_ينف_حمّل_ينف_ملف` | `aegra_cli.env.load_env_file` | دالة |
