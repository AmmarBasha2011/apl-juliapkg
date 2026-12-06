"""مولّد تلقائياً — مكتبة juliapkg لـ APL.

مكتبة juliapkg للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية juliapkg، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JULIAPKG_FUNCS = {
    "جوليابكج_جد_جوليا_جد_جوليا": "juliapkg.find_julia.find_julia",
    "جوليابكج_جد_جوليا_جو_بيست_جوليا_فيرسيون": "juliapkg.find_julia.ju_best_julia_version",
    "جوليابكج_جد_جوليا_جو_جد_جوليا": "juliapkg.find_julia.ju_find_julia",
    "جوليابكج_جد_جوليا_جو_جد_جوليا_نوينستال": "juliapkg.find_julia.ju_find_julia_noinstall",
    "جوليابكج_جد_جوليا_جو_قائمة_جوليا_فيرسيونس": "juliapkg.find_julia.ju_list_julia_versions",
    "جوليابكج_جد_جوليا_جوليا_فيرسيون": "juliapkg.find_julia.julia_version",
    "جوليابكج_حالة_جلب_إعداد": "juliapkg.state.get_config",
    "جوليابكج_حالة_جلب_إعداد_منطقي": "juliapkg.state.get_config_bool",
    "جوليابكج_حالة_جلب_إعداد_وبتس": "juliapkg.state.get_config_opts",
    "جوليابكج_حالة_ريسيت_حالة": "juliapkg.state.reset_state",
    "جوليابكج_ديبس_أضف": "juliapkg.deps.add",
    "جوليابكج_ديبس_اكتب_كور_ديبس": "juliapkg.deps.write_cur_deps",
    "جوليابكج_ديبس_بروجيكت": "juliapkg.deps.project",
    "جوليابكج_ديبس_بكج_سبيك": "juliapkg.deps.PkgSpec",
    "جوليابكج_ديبس_بكج_سبيك_جلستر": "juliapkg.deps.PkgSpec.jlstr",
    "جوليابكج_ديبس_بكج_سبيك_ديبسديكت": "juliapkg.deps.PkgSpec.depsdict",
    "جوليابكج_ديبس_بكج_سبيك_قاموس": "juliapkg.deps.PkgSpec.dict",
    "جوليابكج_ديبس_بيندير": "juliapkg.deps.bindir",
    "جوليابكج_ديبس_جد_ريكويريمينتس": "juliapkg.deps.find_requirements",
    "جوليابكج_ديبس_حدّث": "juliapkg.deps.update",
    "جوليابكج_ديبس_حمّل_كور_ديبس": "juliapkg.deps.load_cur_deps",
    "جوليابكج_ديبس_حمّل_ميتا": "juliapkg.deps.load_meta",
    "جوليابكج_ديبس_ديبس_فيليس": "juliapkg.deps.deps_files",
    "جوليابكج_ديبس_رم": "juliapkg.deps.rm",
    "جوليابكج_ديبس_ريسولف": "juliapkg.deps.resolve",
    "جوليابكج_ديبس_ريكوير_جوليا": "juliapkg.deps.require_julia",
    "جوليابكج_ديبس_ساف_ميتا": "juliapkg.deps.save_meta",
    "جوليابكج_ديبس_ستاتوس": "juliapkg.deps.status",
    "جوليابكج_ديبس_شغّل_سكريبت": "juliapkg.deps.run_script",
    "جوليابكج_ديبس_كان_سكيب_ريسولف": "juliapkg.deps.can_skip_resolve",
    "جوليابكج_ديبس_كور_ديبس_ملف": "juliapkg.deps.cur_deps_file",
    "جوليابكج_ديبس_ليبجوليا": "juliapkg.deps.libjulia",
    "جوليابكج_ديبس_وبينسل_كومبات": "juliapkg.deps.openssl_compat",
    "جوليابكج_ديبس_وفلين": "juliapkg.deps.offline",
    "جوليابكج_ديبس_يديتابل_ديبس_فيليس": "juliapkg.deps.editable_deps_files",
    "جوليابكج_ديبس_يكسيكوتابل": "juliapkg.deps.executable",
    "جوليابكج_كلي_جوليا_بكج_جمّع": "juliapkg.cli.JuliaPkgGroup",
    "جوليابكج_كلي_جوليا_بكج_جمّع_ينفوك": "juliapkg.cli.JuliaPkgGroup.invoke",
    "جوليابكج_كومبات_كومبات": "juliapkg.compat.Compat",
    "جوليابكج_كومبات_كومبات_بارس": "juliapkg.compat.Compat.parse",
    "جوليابكج_كومبات_مدى": "juliapkg.compat.Range",
    "جوليابكج_كومبات_مدى_بارس": "juliapkg.compat.Range.parse",
    "جوليابكج_كومبات_مدى_تيلد": "juliapkg.compat.Range.tilde",
    "جوليابكج_كومبات_مدى_كاريت": "juliapkg.compat.Range.caret",
    "جوليابكج_كومبات_مدى_هل_يمبتي": "juliapkg.compat.Range.is_empty",
    "جوليابكج_كومبات_مدى_هيفين": "juliapkg.compat.Range.hyphen",
    "جوليابكج_كومبات_مدى_يكواليتي": "juliapkg.compat.Range.equality",
    "جوليابكج_ينستال_جوليا_بيست_جوليا_فيرسيون": "juliapkg.install_julia.best_julia_version",
    "جوليابكج_ينستال_جوليا_جلب_ارتش": "juliapkg.install_julia.get_arch",
    "جوليابكج_ينستال_جوليا_جلب_شورت_ارتش": "juliapkg.install_julia.get_short_arch",
    "جوليابكج_ينستال_جوليا_جلب_ليبك": "juliapkg.install_julia.get_libc",
    "جوليابكج_ينستال_جوليا_جلب_وس": "juliapkg.install_julia.get_os",
    "جوليابكج_ينستال_جوليا_دونلود_جوليا": "juliapkg.install_julia.download_julia",
    "جوليابكج_ينستال_جوليا_سجل": "juliapkg.install_julia.log",
    "جوليابكج_ينستال_جوليا_سجل_سكريبت": "juliapkg.install_julia.log_script",
    "جوليابكج_ينستال_جوليا_كل_جوليا_فيرسيونس": "juliapkg.install_julia.all_julia_versions",
    "جوليابكج_ينستال_جوليا_كومباتيبل_جوليا_فيرسيونس": "juliapkg.install_julia.compatible_julia_versions",
    "جوليابكج_ينستال_جوليا_ينستال_جوليا": "juliapkg.install_julia.install_julia",
    "جوليابكج_ينستال_جوليا_ينستال_جوليا_اضمم": "juliapkg.install_julia.install_julia_zip",
    "جوليابكج_ينستال_جوليا_ينستال_جوليا_تار_جز": "juliapkg.install_julia.install_julia_tar_gz",
    "جوليابكج_ينستال_جوليا_ينستال_جوليا_دمج": "juliapkg.install_julia.install_julia_dmg",
}

JULIAPKG_CONSTS = {
    "جوليابكج_جد_جوليا_PIPE": "juliapkg.find_julia.PIPE",
    "جوليابكج_ديبس_META_فيرسيون": "juliapkg.deps.META_VERSION",
}

IMPORT_MODULES = ['juliapkg', 'juliapkg.cli', 'juliapkg.compat', 'juliapkg.deps', 'juliapkg.find_julia', 'juliapkg.install_julia', 'juliapkg.state']
IMPORT_CHECK = r"(?<![\w.])(?:juliapkg)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JULIAPKG_HELP = [
    "# juliapkg - مكتبة juliapkg للغة APL",
]

_JULIAPKG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _juliapkg_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JULIAPKG_CONSTS:
        return JULIAPKG_CONSTS[word]
    if word in JULIAPKG_FUNCS:
        return JULIAPKG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JULIAPKG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JULIAPKG_TOKEN.sub(_juliapkg_replace, text)
