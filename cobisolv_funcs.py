"""مولّد تلقائياً — مكتبة cobisolv لـ APL.

مكتبة cobisolv للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cobisolv، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

COBISOLV_FUNCS = {
    "كوبيسولف_فورمولات_بيناري_فاريابل": "cobisolv.formulate.BinaryVariable",
    "كوبيسولف_فورمولات_فاريابل": "cobisolv.formulate.Variable",
    "كوبيسولف_فورمولات_فاريابل_إلى_يكسبريسيون": "cobisolv.formulate.Variable.to_expression",
    "كوبيسولف_فورمولات_كونسترينت": "cobisolv.formulate.Constraint",
    "كوبيسولف_فورمولات_وبتيميزاتيون_هيلبير": "cobisolv.formulate.OptimizationHelper",
    "كوبيسولف_فورمولات_ونباك_نيستيد_توبليس": "cobisolv.formulate.unpack_nested_tuples",
    "كوبيسولف_فورمولات_يكسبريسيون": "cobisolv.formulate.Expression",
    "كوبيسولف_فورمولات_يكسبريسيون_جد_يكستريم": "cobisolv.formulate.Expression.find_extreme",
    "كوبيسولف_كوبي_كلاود_كوبي_كلاود_بارس_ريسبونس": "cobisolv.cobi_cloud.cobi_cloud.parse_response",
    "كوبيسولف_كوبي_كلاود_كوبي_كلاود_سولف_اسينك": "cobisolv.cobi_cloud.cobi_cloud.solve_async",
    "كوبيسولف_كوبي_كلاود_كوبي_كلاود_سيند_بروبليم": "cobisolv.cobi_cloud.cobi_cloud.send_problem",
    "كوبيسولف_كوبي_كلاود_كوبي_كلاود_كونفيرت_ادجاسينسي": "cobisolv.cobi_cloud.cobi_cloud.convert_adjacency",
    "كوبيسولف_كوبي_كلاود_كوبي_كلاود_كونيكت": "cobisolv.cobi_cloud.cobi_cloud.connect",
    "كوبيسولف_كوبي_كلاود_كوبي_كلاود_ماك_ريكويست": "cobisolv.cobi_cloud.cobi_cloud.make_request",
    "كوبيسولف_وبتيميزاتيون_بروبليم_وبتيميزاتيون_بروبليم": "cobisolv.optimizationProblem.OptimizationProblem",
    "كوبيسولف_وبتيميزاتيون_بروبليم_وبتيميزاتيون_بروبليم_أضف_فاريابل": "cobisolv.optimizationProblem.OptimizationProblem.add_variable",
    "كوبيسولف_وبتيميزاتيون_بروبليم_وبتيميزاتيون_بروبليم_أضف_كونسترينت": "cobisolv.optimizationProblem.OptimizationProblem.add_constraint",
    "كوبيسولف_وبتيميزاتيون_بروبليم_وبتيميزاتيون_بروبليم_تون_لامبدا_اند_سولف": "cobisolv.optimizationProblem.OptimizationProblem.tune_lambda_and_solve",
    "كوبيسولف_وبتيميزاتيون_بروبليم_وبتيميزاتيون_بروبليم_سولف": "cobisolv.optimizationProblem.OptimizationProblem.solve",
    "كوبيسولف_وبتيميزاتيون_بروبليم_وبتيميزاتيون_بروبليم_ضبط_وبجيكتيف": "cobisolv.optimizationProblem.OptimizationProblem.set_objective",
}

COBISOLV_CONSTS = {
    "كوبيسولف_كوبي_كلاود_USE_CLOUD": "cobisolv.cobi_cloud.USE_CLOUD",
    "كوبيسولف_كوبي_كلاود_كوبي_كلاود_USE_CLOUD": "cobisolv.cobi_cloud.cobi_cloud.USE_CLOUD",
}

IMPORT_MODULES = ['cobisolv', 'cobisolv.cobi_cloud', 'cobisolv.cobi_cloud.cobi_cloud', 'cobisolv.formulate', 'cobisolv.optimizationProblem']
IMPORT_CHECK = r"(?<![\w.])(?:cobisolv)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

COBISOLV_HELP = [
    "# cobisolv - مكتبة cobisolv للغة APL",
]

_COBISOLV_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cobisolv_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in COBISOLV_CONSTS:
        return COBISOLV_CONSTS[word]
    if word in COBISOLV_FUNCS:
        return COBISOLV_FUNCS[word] + (open_paren or "")
    return match.group(0)


def COBISOLV_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _COBISOLV_TOKEN.sub(_cobisolv_replace, text)
