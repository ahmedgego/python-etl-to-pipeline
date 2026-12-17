# مشروع ETL واحد: من Python لحد Docker و CI/CD

كود سلسلة **«مشروع ETL واحد: من Python لحد Docker و CI/CD»** على قناة **AGData** ([@AGDataTech](https://www.youtube.com/@AGDataTech)).

بنحوّل سكريبت Python ETL بسيط لـ Pipeline أوتوماتيك، خطوة خطوة وبالمصري: Git و GitHub، وبعدين GitHub Actions، وبعدين Docker و CI/CD.

## المشروع: sales-etl

ملف مبيعات خام بيعدّي على **Extract** ثم **Transform** ثم **Load**، ويطلع ملف نضيف.

```
sales-etl/
├── data/
│   └── sales_raw.csv     الملف الخام (523 صف، داتا وهمية للتعليم)
├── etl.py                السكريبت: extract و transform و load
├── explore.py            أسئلة الحلقة 1 للداتا
├── make_data.py          بيولّد sales_raw.csv من جديد (نفس الملف بالظبط)
├── requirements.txt
└── episodes/             ملاحظات وتمرين كل حلقة
```

> الداتا وهمية بالكامل. الأسماء والطلبات متولّدة بـ `make_data.py`، والمشاكل اللي فيها (تكرار، ومدن مكتوبة بأشكال مختلفة، وكميات فاضية وبالسالب، وأسعار فيها فاصلة، وتواريخ مستحيلة) مزروعة قاصدين عشان نتعلم عليها.

## تشغيل المشروع

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
python etl.py
```

النتيجة المتوقعة:

```
Rows in : 523
Rows out: 483
```

والملف النضيف بيتكتب في `output/sales_clean.csv`.

> شغّل الأوامر وإنت واقف جوه مجلد المشروع. المسار `data/sales_raw.csv` نسبي، ولو شغّلت من مجلد تاني هيطلعلك `FileNotFoundError` (ده فخ الحلقة 2).

## الحلقات

| # | الحلقة | الملاحظات |
|---|---|---|
| 1 | مشروعنا: من CSV إلى ETL Pipeline، هنبني إيه بالظبط؟ | [episodes/E01.md](episodes/E01.md) |
| 2 | تجهيز مشروع Python ETL: نبدأ منين؟ | [episodes/E02.md](episodes/E02.md) |
| 3 | يعني إيه Version Control؟ وليه Data Engineer محتاج Git؟ | [episodes/E03.md](episodes/E03.md) |
| 4 | تثبيت Git وأول Repository: الملف رايح فين؟ | [episodes/E04.md](episodes/E04.md) |
| 5 | أول Commit لمشروع ETL: إيه اللي يدخل، وإيه اللي يفضل بره؟ | [episodes/E05.md](episodes/E05.md) |
| 6 | متابعة التغييرات والرجوع للتاريخ: diff و log و revert و reset | [episodes/E06.md](episodes/E06.md) |
| 7 | Git Branches و Merge: تجرّب من غير خوف، وتدمج بأنهي طريقة؟ | [episodes/E07.md](episodes/E07.md) |

عاوز الكود زي ما كان في حلقة معينة؟ كل حلقة ليها tag من `ep03` لحد `ep07`:

```bash
git switch --detach ep05
```

الحلقات الجاية هتتضاف هنا أول بأول.

## الإصدارات اللي اتجرّب عليها الكود

Python 3.12، و pandas 3.1.2 (ومعاها numpy 2.5.5).
