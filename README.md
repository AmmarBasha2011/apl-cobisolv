Last updated: 2026-12-08

# مكتبة cobisolv للغة APL

مكتبة cobisolv للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cobisolv`.

## التثبيت

```
عمار مكتبة تحميل cobisolv
```

أو من داخل مشروعك:

```apl
استورد cobisolv
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cobisolv`، فلازم تكون متسطبة:

```
pip install cobisolv
```

## الكلمات اللي بتضيفها

**22 عنصراً عربياً** (الدوال: 20، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كوبيسولف_فورمولات_بيناري_فاريابل` | `cobisolv.formulate.BinaryVariable` | دالة |
| `كوبيسولف_فورمولات_فاريابل` | `cobisolv.formulate.Variable` | دالة |
| `كوبيسولف_فورمولات_فاريابل_إلى_يكسبريسيون` | `cobisolv.formulate.Variable.to_expression` | دالة |
| `كوبيسولف_فورمولات_كونسترينت` | `cobisolv.formulate.Constraint` | دالة |
| `كوبيسولف_فورمولات_وبتيميزاتيون_هيلبير` | `cobisolv.formulate.OptimizationHelper` | دالة |
| `كوبيسولف_فورمولات_ونباك_نيستيد_توبليس` | `cobisolv.formulate.unpack_nested_tuples` | دالة |
| `كوبيسولف_فورمولات_يكسبريسيون` | `cobisolv.formulate.Expression` | دالة |
| `كوبيسولف_فورمولات_يكسبريسيون_جد_يكستريم` | `cobisolv.formulate.Expression.find_extreme` | دالة |
| `كوبيسولف_كوبي_كلاود_كوبي_كلاود_بارس_ريسبونس` | `cobisolv.cobi_cloud.cobi_cloud.parse_response` | دالة |
| `كوبيسولف_كوبي_كلاود_كوبي_كلاود_سولف_اسينك` | `cobisolv.cobi_cloud.cobi_cloud.solve_async` | دالة |
| `كوبيسولف_كوبي_كلاود_كوبي_كلاود_سيند_بروبليم` | `cobisolv.cobi_cloud.cobi_cloud.send_problem` | دالة |
| `كوبيسولف_كوبي_كلاود_كوبي_كلاود_كونفيرت_ادجاسينسي` | `cobisolv.cobi_cloud.cobi_cloud.convert_adjacency` | دالة |
| `كوبيسولف_كوبي_كلاود_كوبي_كلاود_كونيكت` | `cobisolv.cobi_cloud.cobi_cloud.connect` | دالة |
| `كوبيسولف_كوبي_كلاود_كوبي_كلاود_ماك_ريكويست` | `cobisolv.cobi_cloud.cobi_cloud.make_request` | دالة |
| `كوبيسولف_وبتيميزاتيون_بروبليم_وبتيميزاتيون_بروبليم` | `cobisolv.optimizationProblem.OptimizationProblem` | دالة |
| `كوبيسولف_وبتيميزاتيون_بروبليم_وبتيميزاتيون_بروبليم_أضف_فاريابل` | `cobisolv.optimizationProblem.OptimizationProblem.add_variable` | دالة |
| `كوبيسولف_وبتيميزاتيون_بروبليم_وبتيميزاتيون_بروبليم_أضف_كونسترينت` | `cobisolv.optimizationProblem.OptimizationProblem.add_constraint` | دالة |
| `كوبيسولف_وبتيميزاتيون_بروبليم_وبتيميزاتيون_بروبليم_تون_لامبدا_اند_سولف` | `cobisolv.optimizationProblem.OptimizationProblem.tune_lambda_and_solve` | دالة |
| `كوبيسولف_وبتيميزاتيون_بروبليم_وبتيميزاتيون_بروبليم_سولف` | `cobisolv.optimizationProblem.OptimizationProblem.solve` | دالة |
| `كوبيسولف_وبتيميزاتيون_بروبليم_وبتيميزاتيون_بروبليم_ضبط_وبجيكتيف` | `cobisolv.optimizationProblem.OptimizationProblem.set_objective` | دالة |
| `كوبيسولف_كوبي_كلاود_USE_CLOUD` | `cobisolv.cobi_cloud.USE_CLOUD` | ثابت |
| `كوبيسولف_كوبي_كلاود_كوبي_كلاود_USE_CLOUD` | `cobisolv.cobi_cloud.cobi_cloud.USE_CLOUD` | ثابت |
