import json, re, math, csv
from rasm import undot
D = json.load(open('dataset.json', encoding='utf-8'))
M = ['chatgpt', 'gemini', 'claude']; RUNS = ['A', 'B']
def load(f, p):
    out = {}
    for l in open(f, encoding='utf-8'):
        m = re.match(rf'^({p}\d\d)\.\s*(.*)$', l.strip())
        if m: out[m.group(1)] = m.group(2).strip()
    return out
def clean(s):
    s = re.sub('[ً-ٰٟـ]', '', s); s = re.sub(r'[^\w\s]', ' ', s); return ' '.join(s.split())
def norm(s, lenient=True):
    s = clean(s)
    if lenient: s = re.sub('[أإآ]', 'ا', s).replace('ة', 'ه').replace('ى', 'ي')
    return s
def lev(a, b):
    p = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        c = [i]
        for j, y in enumerate(b, 1): c.append(min(p[j] + 1, c[j - 1] + 1, p[j - 1] + (x != y)))
        p = c
    return p[-1]
def wilson(k, n, z=1.96):
    p = k / n; d = 1 + z * z / n; c = p + z * z / (2 * n); h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return round(100 * (c - h) / d, 1), round(100 * (c + h) / d, 1)
def mcnemar(a, b):
    b01 = sum(1 for x, y in zip(a, b) if x and not y); b10 = sum(1 for x, y in zip(a, b) if y and not x); n = b01 + b10
    if n == 0: return 1.0
    k = min(b01, b10); p = 2 * sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n
    return round(min(p, 1.0), 4)
items = D['restore']; main = [x for x in items if not x['cat'].startswith('أمثال معدلة')]
S = {}; rows = []; vec = {}
for m in M:
    S[m] = {}
    for r in RUNS:
        O = load(f'results/v2/{m}_restore_{r}.txt', 'R')
        ex = []; strict = 0; tw = cw = 0; ce = ct = 0; skel = []; cats = {}
        for it in items:
            o = O.get(it['id'], '')
            e = norm(o) == norm(it['text']); s_ = norm(o, False) == norm(it['text'], False)
            sk = clean(undot(o)) == clean(it['rasm'])
            ref = norm(it['text']).split(); hyp = norm(o).split()
            ok = max(len(ref) - lev(ref, hyp), 0)
            if it in main:
                ex.append(e); strict += s_; tw += len(ref); cw += ok; skel.append(sk)
                ce += lev(norm(it['text']), norm(o)); ct += len(norm(it['text']))
            c = cats.setdefault(it['cat'], [0, 0]); c[0] += e; c[1] += 1
            rows.append([m, r, it['id'], it['cat'], it['text'], it['rasm'], o, int(e), int(sk)])
        vec[(m, r)] = ex
        S[m][r] = dict(exact=sum(ex), strict=strict, n=len(main), ci=wilson(sum(ex), len(main)), word=round(100 * cw / tw, 1),
                       char=round(100 * (1 - ce / ct), 1), skel=sum(skel), cats={k: v[0] for k, v in cats.items()},
                       wrong=[it['id'] for it, e in zip(main, ex) if not e])
    Q = load(f'results/v2/{m}_q2step.txt', 'Q'); qa = qr = 0; qwrong = []
    for q in D['questions']:
        line = Q.get(q['id'], ''); qtxt, _, ans = line.partition('=>')
        a_ok = any(norm(x) in norm(ans) for x in q['answers']); r_ok = norm(qtxt) == norm(q['text'])
        qa += a_ok; qr += r_ok
        if not (a_ok and r_ok): qwrong.append((q['id'], q['text'], line))
    S[m]['q'] = dict(answer=qa, restored=qr, wrong=qwrong)
S['mcnemar'] = {f'{a}-{b}-{r}': mcnemar(vec[(a, r)], vec[(b, r)]) for r in RUNS for a, b in (('chatgpt', 'gemini'), ('chatgpt', 'claude'), ('gemini', 'claude'))}
S['consistency'] = {m: sum(1 for x, y in zip(vec[(m, 'A')], vec[(m, 'B')]) if x == y) for m in M}
json.dump(S, open('results/v2/summary.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
with open('results/v2/all_restore.csv', 'w', encoding='utf-8-sig', newline='') as f:
    w = csv.writer(f); w.writerow(['model', 'run', 'id', 'category', 'original', 'rasm_given', 'model_output', 'exact', 'fits_rasm']); w.writerows(rows)
for m in M:
    for r in RUNS: print(m, r, {k: v for k, v in S[m][r].items()})
    print(m, 'Q', S[m]['q'])
print(S['mcnemar'], S['consistency'])
for row in rows:
    if not row[7]: print(row[0], row[1], row[2], '|', row[4], '|', row[6], '| fits' if row[8] else '| BREAK')
