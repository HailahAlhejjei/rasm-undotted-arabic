# حين تختفي النقاط: هل تقرأ النماذج اللغوية الكبيرة الرسمَ العربيَّ المجرَّد؟

**When the Dots Disappear: Can Large Language Models Read Undotted Arabic Script?**

إعداد: هيلة عبدالرحمن صالح الحجي، تخصص تقنية البرمجة وتطوير الويب
إشراف: د. ابتهال أحمد العبلاني، رئيسة مركز البحث والابتكار التقني
ديسمبر 2026م / رجب 1448هـ

يضم هذا المستودع البحث كاملاً، ومعه كل ما يلزم لإعادة حساب نتائجه: أداة حذف النقاط، والجمل، ونصوص الطلبات، وإجابات النماذج الخام، وبرنامج التقييم.

This repository holds the full paper and everything needed to reproduce its numbers: the undotting tool, the sentences, the prompts, the raw model outputs and the scoring script.

## المحتويات / Contents

| الملف / File | الوصف / Description |
|---|---|
| `حين تختفي النقاط - هيلة الحجي.pdf` | البحث كاملاً / The full paper (PDF) |
| `حين تختفي النقاط - هيلة الحجي.docx` | البحث كاملاً / The full paper (Word) |
| `rasm.py` | أداة تحويل النص المعجم إلى الرسم المجرد / Converts dotted Arabic to undotted rasm |
| `dataset.py`, `dataset.json` | 45 جملة و20 سؤالاً / 45 sentences and 20 questions |
| `prompt_restore_A.txt`, `prompt_restore_B.txt` | طلبا الإعجام بترتيبين عشوائيين / Re-dotting prompts, two shuffled orders |
| `prompt_q2step.txt`, `prompt_q_dotted.txt` | طلبات الأسئلة / Question prompts |
| `results/v2/*_restore_A.txt`, `*_restore_B.txt`, `*_q2step.txt` | إجابات ChatGPT وGemini وClaude الخام / Raw outputs of ChatGPT, Gemini and Claude |
| `score2.py` | برنامج التقييم والإحصاء / Scoring and statistics |
| `results/v2/summary.json`, `all_restore.csv` | النتائج / Results |
| `chart2.py`, `results/v2/chart_errors.png` | الشكل البياني / Figure |

## إعادة الحساب / Reproduce

```
pip install matplotlib
python score2.py    # rewrites results/v2/summary.json and all_restore.csv
python chart2.py    # redraws the figure
```

`score2.py` reproduces `summary.json` byte for byte from the raw outputs.

## ملاحظات / Notes

- جُمعت الإجابات من واجهات المحادثة العامة في ديسمبر 2026، فالنتائج تخص المنتجات في ذلك الوقت لا النماذج في ذاتها.
  Outputs were collected through the public chat interfaces in December 2026.
- `rasm.py` يطبق رسماً حديثاً مجرداً (تحذف الهمزة المحمولة وتبقى الهمزة المفردة)، لا الرسم التاريخي بحذافيره.
  `rasm.py` implements a modern undotted rasm, not the exact historical one.

## الترخيص / License

Code: MIT. Data, outputs and paper: CC BY 4.0. Please cite the paper if you use them.
