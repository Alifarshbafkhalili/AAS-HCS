# AAS-HCS Core 0.1.2
## Adaptive Agent-based Human Complex Systems

**Developed by Farabod Gostaran Atlas Accelerator — Ali Farshbaf Khalili**  
**Contact:** alifarshbafkhalili@gmail.com  
**License:** Proprietary. Every use requires prior written authorization. See `LICENSE`.

> Public repository access is for project visibility and inspection. It does not grant permission to run, use, copy, modify, redistribute, or commercially exploit AAS-HCS. The technical terms of the hosting platform remain applicable.

---

# 1. English

## Overview
AAS-HCS is an agent-based framework for simulating human complex systems. Core 0.1.2 provides a Phase-1 foundation for population and demographic simulation, persistent individual identity, life-cycle events, event-sourced records, genealogy, reproducible runs, scenario comparison, and reporting.

It is a simulation framework, not a validated forecasting system for a real population. Synthetic outputs must not be presented as real-world forecasts without independent calibration and historical validation.

## Implemented in Core 0.1.2
- Persistent individual identifiers (UUID and display IDs).
- Birth, marriage, widowhood, divorce, death, and optional migration events.
- Population balance invariant: `N = N0 + B - D + I - O`.
- Append-only SQLite event log and event replay.
- Genealogy queries and structural validation.
- Age-specific fertility, Gompertz–Makeham mortality, and life-table calculations.
- Leslie-matrix comparison based on rates realized by the same run.
- Reproducibility metadata: seed, configuration hash, and run ID.
- SQLite, CSV, JSON, charts, and self-contained HTML reports.
- Scenario Lab for comparing configurations.
- Country parameter presets, including an Iran 2024 preset based on published indicators.

## Roadmap / not yet implemented
- Full time-varying multiplex social-network analysis: Phase 2.
- Operational AAS-Pro integration: Phase 3. The current adapter is an interface contract; `AASProBridge.integrate()` is not implemented.
- Epidemic/health, economy, education, and environment engines: Phase 4.
- Sensitivity analysis and Monte Carlo campaigns: Phase 5.
- Dashboard/platform: Phase 6.

## Scientific limitations
The Iran preset is a parameterized scenario, not a forecast of Iran's future population. Its initial age structure is not a reconstruction of the actual national age pyramid. Marriage and divorce use model assumptions. Fertility is mediated by modeled unions, so achieved TFR can differ from the target. Leslie comparison is an internal consistency check using rates from the same run, not independent empirical validation. Stochastic variation is material at small population sizes. Cross-platform floating-point differences may occur. Epidemic, economy, education, and environment subsystems are not included in Core 0.1.2.

## Requirements
- Python 3.8+
- Python standard library for the core
- Optional `matplotlib` for charts and reporting

## Command examples
These are documentation examples only. Execution requires prior written authorization under `LICENSE`.

```bash
python main_aas_hcs.py
python main_aas_hcs.py --pop 2000 --years 30 --seed 11
python main_aas_hcs.py --preset iran --pop 2000 --years 50 --seed 7
python run_scenarios.py --pop 1000 --years 50 --seed 7
python -m unittest discover -s tests -v
```

## Outputs and citation
Typical outputs include SQLite event data, census CSV, JSON run summaries, charts, and HTML reports. For any authorized research use, cite the exact software version and, where applicable, the seed and configuration. See `CITATION.cff`. Citation does not replace permission.

---

# 2. 简体中文

## 项目简介
AAS-HCS 是一个用于复杂人类系统仿真的基于主体（Agent-Based）框架。Core 0.1.2 提供第一阶段基础能力，包括人口与人口统计仿真、个体永久身份、生命周期事件、事件溯源记录、家谱关系、可复现实验、情景比较和报告生成。

本项目是仿真框架，并非针对真实人口的已验证预测系统。未经独立校准和历史验证，不得将合成人口输出描述为现实预测。

## Core 0.1.2 已实现
- 个体永久标识（UUID 和显示编号）。
- 出生、婚姻、丧偶、离婚、死亡及可选迁移事件。
- 人口平衡不变量：`N = N0 + B - D + I - O`。
- SQLite 只追加事件日志及事件重放。
- 家谱查询和结构校验。
- 年龄别生育率、Gompertz–Makeham 死亡率及生命表计算。
- 基于同一次运行实际生成率的 Leslie 矩阵比较。
- seed、配置哈希和运行编号等可复现元数据。
- SQLite、CSV、JSON、图表和独立 HTML 报告。
- 用于比较配置的 Scenario Lab。
- 国家参数预设，包括基于已发布指标的伊朗 2024 预设。

## 路线图／尚未实现
第二阶段：完整时变多层社会网络分析。第三阶段：AAS-Pro 实际运行集成；当前仅有适配器接口约定，`AASProBridge.integrate()` 尚未实现。第四阶段：流行病/健康、经济、教育和环境引擎。第五阶段：敏感性分析和蒙特卡洛实验。第六阶段：仪表板/平台。

## 科学限制
伊朗预设是参数化场景，不是伊朗未来人口预测；初始年龄结构不是实际国家年龄金字塔重建。婚姻和离婚采用模型假设。生育受模型中的婚姻关系影响，实际 TFR 可能不同于目标值。Leslie 比较是基于同次运行数据的内部一致性检查，并非独立实证验证。小规模人口的随机波动不可忽略。不同平台可能出现浮点差异。Core 0.1.2 不包含流行病、经济、教育和环境子系统。

## 环境要求
Python 3.8 或更高版本；核心使用 Python 标准库；`matplotlib` 为图表和报告的可选依赖。

## 命令示例
以下仅为文档示例。根据 `LICENSE`，执行前必须取得书面授权。

```bash
python main_aas_hcs.py
python main_aas_hcs.py --pop 2000 --years 30 --seed 11
python main_aas_hcs.py --preset iran --pop 2000 --years 50 --seed 7
python run_scenarios.py --pop 1000 --years 50 --seed 7
python -m unittest discover -s tests -v
```

---

# 3. فارسی

## معرفی
AAS-HCS چارچوبی عامل‌محور برای شبیه‌سازی سیستم‌های پیچیده انسانی است. نسخه Core 0.1.2 زیرساخت فاز نخست را برای شبیه‌سازی جمعیت و جمعیت‌شناسی، هویت پایدار افراد، رویدادهای چرخه عمر، ثبت رویدادمحور، روابط نسبی، اجرای بازتولیدپذیر، مقایسه سناریوها و گزارش‌گیری فراهم می‌کند.

این پروژه چارچوب شبیه‌سازی است، نه سامانه پیش‌بینی تأییدشده برای جمعیت واقعی. خروجی جمعیت مصنوعی بدون کالیبراسیون مستقل و اعتبارسنجی تاریخی نباید پیش‌بینی دنیای واقعی معرفی شود.

## قابلیت‌های پیاده‌سازی‌شده
- شناسه پایدار افراد (UUID و شناسه نمایشی).
- رویدادهای تولد، ازدواج، بیوگی، طلاق، مرگ و مهاجرت اختیاری.
- ناوردای تراز جمعیت: `N = N0 + B - D + I - O`.
- دفتر رویداد append-only مبتنی بر SQLite و بازسازی از رویدادها.
- جست‌وجوی شجره و اعتبارسنجی ساختاری.
- باروری وابسته به سن، مرگ‌ومیر Gompertz–Makeham و محاسبات جدول عمر.
- مقایسه Leslie بر اساس نرخ‌های محقق‌شده در همان اجرا.
- فراداده بازتولیدپذیری شامل seed، هش پیکربندی و شناسه اجرا.
- خروجی SQLite، CSV، JSON، نمودار و گزارش HTML مستقل.
- Scenario Lab برای مقایسه پیکربندی‌ها.
- پیش‌تنظیم‌های پارامتری کشورها، از جمله پیش‌تنظیم ایران ۲۰۲۴ بر پایه شاخص‌های منتشرشده.

## نقشه راه و موارد پیاده‌سازی‌نشده
فاز ۲: تحلیل کامل شبکه اجتماعی چندلایه و زمان‌مند. فاز ۳: اتصال عملیاتی AAS-Pro؛ در حال حاضر فقط قرارداد رابط آداپتور وجود دارد و `AASProBridge.integrate()` پیاده‌سازی نشده است. فاز ۴: موتورهای بیماری/سلامت، اقتصاد، آموزش و محیط‌زیست. فاز ۵: تحلیل حساسیت و مونت‌کارلو. فاز ۶: داشبورد و پلتفرم.

## محدودیت‌های علمی
پیش‌تنظیم ایران سناریوی پارامتری است، نه پیش‌بینی جمعیت آینده ایران. ساختار سنی اولیه بازسازی هرم سنی واقعی کشور نیست. ازدواج و طلاق بر فرض‌های مدل متکی‌اند. باروری در چارچوب زوج‌های مدل‌شده اعمال می‌شود و TFR محقق‌شده ممکن است با هدف تفاوت داشته باشد. مقایسه Leslie آزمون سازگاری درونی بر اساس داده‌های همان اجراست، نه اعتبارسنجی تجربی مستقل. نوسان تصادفی در جمعیت کوچک قابل‌توجه است. اختلاف ممیز شناور میان پلتفرم‌ها ممکن است رخ دهد. زیرسامانه‌های بیماری، اقتصاد، آموزش و محیط‌زیست در Core 0.1.2 وجود ندارند.

## پیش‌نیازها
Python 3.8 یا بالاتر؛ کتابخانه استاندارد Python؛ `matplotlib` به‌صورت اختیاری برای نمودار و گزارش.

## نمونه فرمان‌ها
این فرمان‌ها صرفاً نمونه مستنداتی‌اند. اجرای نرم‌افزار طبق `LICENSE` نیازمند اجازه کتبی قبلی است.

```bash
python main_aas_hcs.py
python main_aas_hcs.py --pop 2000 --years 30 --seed 11
python main_aas_hcs.py --preset iran --pop 2000 --years 50 --seed 7
python run_scenarios.py --pop 1000 --years 50 --seed 7
python -m unittest discover -s tests -v
```

## خروجی و ارجاع
خروجی‌های متداول شامل پایگاه رویدادی SQLite، فایل census با قالب CSV، خلاصه JSON، نمودارها و گزارش HTML است. در استفاده پژوهشی مجاز، نسخه دقیق نرم‌افزار و در صورت ارتباط seed و پیکربندی را ذکر کنید. ارجاع جایگزین مجوز نیست.

---

# 4. Русский

## Обзор
AAS-HCS — агентный фреймворк моделирования сложных человеческих систем. Core 0.1.2 предоставляет основу первого этапа для моделирования населения и демографии, постоянной идентификации индивидов, событий жизненного цикла, событийного журнала, генеалогии, воспроизводимых запусков, сравнения сценариев и отчётности.

Это фреймворк моделирования, а не проверенная система прогнозирования реального населения. Синтетические результаты нельзя представлять как реальные прогнозы без независимой калибровки и исторической проверки.

## Реализованные возможности
- Постоянные идентификаторы индивидов (UUID и отображаемые ID).
- Рождение, брак, вдовство, развод, смерть и необязательная миграция.
- Инвариант баланса населения: `N = N0 + B - D + I - O`.
- Добавляемый журнал событий SQLite и восстановление по событиям.
- Генеалогические запросы и структурная проверка.
- Возрастная рождаемость, смертность Gompertz–Makeham и расчёт таблиц смертности.
- Сравнение с матрицей Лесли на основе фактических коэффициентов того же запуска.
- Метаданные воспроизводимости: seed, хеш конфигурации и Run ID.
- SQLite, CSV, JSON, графики и автономные HTML-отчёты.
- Scenario Lab для сравнения конфигураций.
- Страновые пресеты параметров, включая пресет Ирана 2024 на основе опубликованных показателей.

## Дорожная карта / ещё не реализовано
Этап 2: полный анализ временных многослойных социальных сетей. Этап 3: операционная интеграция AAS-Pro; сейчас имеется только контракт адаптера, `AASProBridge.integrate()` не реализован. Этап 4: эпидемии/здоровье, экономика, образование и окружающая среда. Этап 5: анализ чувствительности и Монте-Карло. Этап 6: панель управления и платформа.

## Научные ограничения
Пресет Ирана является параметризованным сценарием, а не прогнозом населения Ирана. Начальная возрастная структура не реконструирует фактическую национальную пирамиду. Брак и развод основаны на модельных предположениях. Рождаемость моделируется внутри союзов, поэтому фактический TFR может отличаться от целевого. Сравнение с Leslie — внутренняя проверка согласованности по данным того же запуска, а не независимая эмпирическая валидация. При малой численности случайные колебания существенны. Возможны межплатформенные различия с плавающей точкой. Подсистемы эпидемий, экономики, образования и окружающей среды в Core 0.1.2 отсутствуют.

## Требования
Python 3.8+; стандартная библиотека Python; `matplotlib` необязателен для графиков и отчётов.

## Примеры команд
Это только примеры документации. Запуск требует предварительного письменного разрешения согласно `LICENSE`.

```bash
python main_aas_hcs.py
python main_aas_hcs.py --pop 2000 --years 30 --seed 11
python main_aas_hcs.py --preset iran --pop 2000 --years 50 --seed 7
python run_scenarios.py --pop 1000 --years 50 --seed 7
python -m unittest discover -s tests -v
```

---

# 5. العربية

## نظرة عامة
AAS-HCS إطار محاكاة قائم على الوكلاء للأنظمة البشرية المعقدة. يوفر Core 0.1.2 أساس المرحلة الأولى لمحاكاة السكان والديموغرافيا، والهوية الدائمة للأفراد، وأحداث دورة الحياة، وسجل الأحداث، والأنساب، والتشغيل القابل لإعادة الإنتاج، ومقارنة السيناريوهات وإعداد التقارير.

هذا إطار محاكاة وليس نظاماً معتمداً للتنبؤ بسكان حقيقيين. ولا يجوز تقديم نتائج السكان الاصطناعيين كتوقعات واقعية دون معايرة مستقلة وتحقق تاريخي.

## الوظائف المنفذة
- معرّفات دائمة للأفراد (UUID ومعرّفات عرض).
- أحداث الولادة والزواج والترمل والطلاق والوفاة والهجرة الاختيارية.
- ثابت توازن السكان: `N = N0 + B - D + I - O`.
- سجل أحداث SQLite تراكمي وإعادة بناء الحالة من الأحداث.
- استعلامات الأنساب والتحقق البنيوي.
- الخصوبة حسب العمر ووفيات Gompertz–Makeham وحساب جداول الحياة.
- مقارنة Leslie استناداً إلى المعدلات المحققة في التشغيل نفسه.
- بيانات إعادة الإنتاج: seed وبصمة الإعدادات ومعرّف التشغيل.
- مخرجات SQLite وCSV وJSON ورسوم وتقارير HTML مستقلة.
- مختبر السيناريوهات لمقارنة الإعدادات.
- إعدادات مسبقة لمعلمات الدول، ومنها إعداد إيران 2024 استناداً إلى مؤشرات منشورة.

## خارطة الطريق / ما لم ينفذ بعد
المرحلة 2: تحليل كامل للشبكات الاجتماعية متعددة الطبقات والمتغيرة زمنياً. المرحلة 3: التكامل التشغيلي مع AAS-Pro؛ المتاح حالياً عقد adapter فقط ولم تُنفذ `AASProBridge.integrate()`. المرحلة 4: محركات الأوبئة/الصحة والاقتصاد والتعليم والبيئة. المرحلة 5: تحليل الحساسية ومونت كارلو. المرحلة 6: لوحة المعلومات والمنصة.

## القيود العلمية
إعداد إيران سيناريو قائم على معلمات وليس توقعاً لمستقبل السكان. البنية العمرية الأولية ليست إعادة بناء للهرم العمري الفعلي. تعتمد ديناميكيات الزواج والطلاق على افتراضات النموذج. تُنمذج الخصوبة ضمن الزيجات، وقد يختلف TFR المحقق عن المستهدف. مقارنة Leslie اختبار اتساق داخلي باستخدام بيانات التشغيل نفسه وليست تحققاً تجريبياً مستقلاً. يكون التباين العشوائي مهماً عند صغر السكان. وقد تظهر فروق حسابية بين المنصات. ولا تتضمن Core 0.1.2 أنظمة الأوبئة أو الاقتصاد أو التعليم أو البيئة.

## المتطلبات
Python 3.8 أو أحدث؛ مكتبة Python القياسية؛ و`matplotlib` اختياري للرسوم والتقارير.

## أمثلة الأوامر
هذه أمثلة توثيقية فقط. يتطلب التشغيل إذناً كتابياً مسبقاً وفق `LICENSE`.

```bash
python main_aas_hcs.py
python main_aas_hcs.py --pop 2000 --years 30 --seed 11
python main_aas_hcs.py --preset iran --pop 2000 --years 50 --seed 7
python run_scenarios.py --pop 1000 --years 50 --seed 7
python -m unittest discover -s tests -v
```

## المخرجات والاستشهاد
تشمل المخرجات المعتادة قاعدة أحداث SQLite وملف census بصيغة CSV وملخص JSON ورسومات وتقارير HTML. في أي استخدام بحثي مصرح به، يجب تحديد الإصدار الدقيق وseed والإعدادات عند الاقتضاء. الاستشهاد لا يحل محل الإذن.
