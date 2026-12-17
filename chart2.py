import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, arabic_reshaper
from bidi.algorithm import get_display
from matplotlib import font_manager as fm
A = lambda s: s
fp = fm.FontProperties(fname='C:/Windows/Fonts/trado.ttf', size=15)
fpb = fm.FontProperties(fname='C:/Windows/Fonts/tradbdo.ttf', size=16)
types = ['اختلاق كلمات', 'حذف أو إضافة جزئية', 'تعديل إملائي أو لهجي', 'يحتملها الرسم وتخطئ', 'قراءة بديلة مقبولة']
cols = ['#6B1E2E', '#A3576A', '#C9A27E', '#8C8C8C', '#B8913A']
data = {'ChatGPT': [10, 4, 5, 1, 1], 'Gemini': [2, 0, 1, 0, 2], 'Claude': [0, 0, 0, 0, 1]}
fig, ax = plt.subplots(figsize=(9, 4.4), dpi=200)
models = ['Claude', 'Gemini', 'ChatGPT']
for i, m in enumerate(models):
    left = 0
    for t, c, v in zip(types, cols, data[m]):
        if v:
            ax.barh(i, v, left=left, color=c, edgecolor='white', height=0.6)
            ax.text(left + v / 2, i, str(v), ha='center', va='center', color='white', fontsize=10, fontweight='bold')
        left += v
    ax.text(left + 0.3, i, str(left), va='center', fontsize=10, color='#333')
ax.set_yticks(range(3)); ax.set_yticklabels(models, fontsize=11)
ax.set_xlabel(A('عدد الإجابات غير المطابقة للأصل (من 80 محاولة لكل نموذج)'), fontproperties=fp)
ax.set_xlim(0, 23); ax.spines[['top', 'right']].set_visible(False)
h = [plt.Rectangle((0, 0), 1, 1, color=c) for c in cols]
ax.legend(h, [A(t) for t in types], prop=fp, loc='upper center', bbox_to_anchor=(0.5, -0.28), frameon=False, ncol=3)
plt.tight_layout(); plt.savefig('results/v2/chart_errors.png'); print('ok')
