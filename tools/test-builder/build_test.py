"""Checkpoint test builder: <Sxx>/test_content.py → test/data/<Sxx>.json (online test, test/index.html).

    python3 build_test.py S12

* Options are shuffled once here (balanced A/B/C/D, no three equal letters in a row) — this order is the
  canonical one: it is used by the teacher's PDF key, by the admin page and in the answers sent to the
  Google Sheet. The online page shuffles the options again for each student but always reports the
  canonical letter.
* The answer key + explanations are stored XOR-encoded (field "k") so they are not readable at a glance
  in the page data. This is NOT security: the page needs the key to mark the test in the browser.
"""
import base64, importlib.util, json, os, random, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
L = 'ABCD'


def load(sid):
    p = os.path.join(HERE, sid, 'test_content.py')
    spec = importlib.util.spec_from_file_location('tc_' + sid, p)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def balanced_positions(n, seed):
    r = random.Random(seed)
    pos = [i % 4 for i in range(n)]
    r.shuffle(pos)
    for _ in range(500):                                  # avoid 3 identical letters in a row
        bad = [i for i in range(2, n) if pos[i] == pos[i - 1] == pos[i - 2]]
        if not bad: break
        i = bad[0]; j = r.randrange(n); pos[i], pos[j] = pos[j], pos[i]
    return pos


def arrange(items, seed, prefix):
    pos = balanced_positions(len(items), seed)
    r = random.Random(seed + '-d')
    out = []
    for n, ((sid, q, opts, why), p) in enumerate(zip(items, pos), 1):
        wrong = list(opts[1:]); r.shuffle(wrong)
        o = wrong[:p] + [opts[0]] + wrong[p:]
        assert o[p] == opts[0] and len(set(o)) == 4, q
        out.append(dict(id=f'{prefix}{n}', sid=sid, q=q, opts=o, ans=p, why=why, correct=opts[0]))
    return out


def arranged(sid):
    m = load(sid)
    return m, arrange(m.PART_A, sid + '-MCQ-A', 'A'), arrange(m.PART_B, sid + '-MCQ-B', 'B')


def encode(obj, sid):
    raw = json.dumps(obj, ensure_ascii=False, separators=(',', ':')).encode('utf-8')
    key = ('gt246-' + sid).encode()
    return base64.b64encode(bytes(b ^ key[i % len(key)] for i, b in enumerate(raw))).decode()


def build(sid):
    m, A, B = arranged(sid)
    parts = [
        dict(key='A', title='Part A · Communication situations', sub='Choose the best thing to say in each situation.',
             minutes=m.MINUTES['A'], items=[dict(id=x['id'], sid=x['sid'], q=x['q'], options=x['opts']) for x in A]),
        dict(key='B', title='Part B · Grammar', sub='Choose the correct answer to complete each sentence.',
             minutes=m.MINUTES['B'], items=[dict(id=x['id'], sid=x['sid'], q=x['q'], options=x['opts']) for x in B]),
    ]
    key = {x['id']: [x['ans'], x['why']] for x in A + B}
    data = dict(session=sid, title=m.TITLE, kind='checkpoint', parts=parts, k=encode(key, sid))
    os.makedirs(os.path.join(ROOT, 'test', 'data'), exist_ok=True)
    out = os.path.join(ROOT, 'test', 'data', sid + '.json')
    with open(out, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    dist = {c: sum(1 for x in A + B if L[x['ans']] == c) for c in L}
    print(f'{sid}: A {len(A)} · B {len(B)} · answers {dist} → {os.path.relpath(out, ROOT)}')


if __name__ == '__main__':
    for s in sys.argv[1:] or ['S12']:
        build(s.upper())
