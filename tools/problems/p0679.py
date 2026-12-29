"""679. 24 Game"""

PROBLEM = dict(
    num=679,
    slug='24-game',
    title='24 Game',
    diff='Hard',
    topic='Backtracking',
    spec=r"""
Four cards show numbers from 1 to 9. Return whether `+ - * /` and parentheses can combine all four to 24. Division is exact (not integer division); signs cannot be used as a unary minus, and digits cannot be joined.

**Example**
```
[4,1,8,7] → true   ((8 − 4) × (7 − 1))
[1,2,1,2] → false
```

**Constraints**
* exactly four cards
""",
    test=r"""
static TwentyFourGame solution;

TEST(examples) {
    expectTrue(solution.judgePoint24({4, 1, 8, 7}));
    expectFalse(solution.judgePoint24({1, 2, 1, 2}));
    expectTrue(solution.judgePoint24({3, 3, 8, 8}));
    expectTrue(solution.judgePoint24({1, 3, 4, 6}));
    expectFalse(solution.judgePoint24({1, 1, 1, 1}));
}
""",
    versions=[
        dict(
            name='Sets of values for each subset',
            idea='Compute all values that each subset of cards can produce.',
            approach=r"""
**Combine subsets.** A set of cards is split into two parts in every way; each value of the first is combined with each value of the second. Fractions are stored as reduced pairs of whole numbers, so nothing is rounded.

* Time: **O(1)** — 15 subsets with a limited number of values.
* Space: **O(1)** — the sets of values.
""",
            code=r"""
class TwentyFourGame {
public:
    bool judgePoint24(const std::vector<int>& cards) {
        std::vector<MyHashSet<long long>> values(16);  // fraction p/q stored as p * 2^20 + q
        for (int set = 1; set < 16; ++set) {
            MyHashSet<long long>& out = values[set];
            const auto bits = static_cast<unsigned>(set);
            if (std::has_single_bit(bits)) out.insert(pack(cards[std::countr_zero(bits)], 1));
            for (int a = (set - 1) & set; a > 0; a = (a - 1) & set) {
                for (long long x : values[a]) {
                    for (long long y : values[set ^ a]) {
                        long long p = x >> 20, q = x & 0xFFFFF, r = y >> 20, s = y & 0xFFFFF;
                        out.insert(pack(p * s + r * q, q * s));
                        out.insert(pack(std::abs(p * s - r * q), q * s));
                        out.insert(pack(p * r, q * s));
                        if (r != 0) out.insert(pack(p * s, q * r));
                    }
                }
            }
        }
        return values[15].contains(pack(24, 1));
    }

private:
    long long pack(long long p, long long q) {
        long long divisor = std::gcd(p, q);
        return ((p / divisor) << 20) + q / divisor;
    }
};
""",
            tc='1',
            sc='1',
            trace=r"""
function run(c) {
  const f = x => (Math.abs(x - Math.round(x)) < 1e-9 ? String(Math.round(x)) : x.toFixed(2)), V = []; A.step('Find all values for each set of cards, from small to large sets.', A.arr('cards', c)); const order = [...Array(16).keys()].slice(1); for (const s of order) { const m = new Map(); const add = v => { if (isFinite(v)) m.set(v.toFixed(6), v); }; const idx = [0, 1, 2, 3].filter(i => s >> i & 1); if (idx.length === 1) add(c[idx[0]]); for (let a = (s - 1) & s; a; a = (a - 1) & s) for (const x of V[a]) for (const y of V[s ^ a]) { add(x + y); add(Math.abs(x - y)); add(x * y); if (y) add(x / y); } V[s] = [...m.values()].sort((x, y) => x - y); if (idx.length > 1) A.step(`Cards ${idx.map(i => c[i]).join(', ')}: ${V[s].length} values${V[s].length > 14 ? ', the first are shown' : ''}.`, A.arr('cards', c, { hl: Object.fromEntries(idx.map(i => [i, 'cur'])) }), A.arr('values', V[s].slice(0, 14).map(f), { noIdx: true })); } const o = V[15].some(x => Math.abs(x - 24) < 1e-6); A.step(o ? '24 is among the values of all four cards.' : '24 is not among the values of all four cards.', A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Impossible', '[1,2,1,2]', () => run([1, 2, 1, 2]));
A.scenario('Whole numbers', '[4,1,8,7]', () => run([4, 1, 8, 7]));
""",
        ),
        dict(
            name='Combine two numbers at a time',
            idea='Pick two numbers, replace them by one result, and go on until a single number is left.',
            approach=r"""
**Every expression is a sequence of pairings.** Some operation is computed first, on two of the numbers; its result replaces them. Try all pairs and all operations (both orders for minus and divide). With four, three and two numbers there are only a few thousand sequences. Compare with 24 up to a tiny tolerance, as divisions are not exact in `double`.

* Time: **O(1)** — at most 6 · 6 · 3 · 6 · 1 · 6 = 3888 sequences.
* Space: **O(1)** — at most three nested lists.
""",
            code=r"""
class TwentyFourGame {
public:
    bool judgePoint24(const std::vector<int>& cards) { return solve({cards.begin(), cards.end()}); }

private:
    bool solve(const std::vector<double>& a) {
        int n = std::ssize(a);
        if (n == 1) return std::abs(a[0] - 24) < 1e-6;
        for (int i = 0; i < n; ++i) {
            for (int j = i + 1; j < n; ++j) {
                std::vector<double> next;
                for (int k = 0; k < n; ++k) {
                    if (k != i && k != j) next.push_back(a[k]);
                }
                double x = a[i], y = a[j];
                std::vector<double> results = {x + y, x - y, y - x, x * y};
                if (y != 0) results.push_back(x / y);
                if (x != 0) results.push_back(y / x);
                for (double r : results) {
                    next.push_back(r);
                    if (solve(next)) return true;
                    next.pop_back();
                }
            }
        }
        return false;
    }
};
""",
            trace=r"""
function run(c) {
  const f = x => (Math.abs(x - Math.round(x)) < 1e-9 ? String(Math.round(x)) : x.toFixed(2)); let tried = 0; const fin = []; const S = (a, h) => { if (a.length === 1) { tried++; if (fin.length < 200) fin.push(a[0]); return Math.abs(a[0] - 24) < 1e-6 ? h : null; } for (let i = 0; i < a.length; i++) for (let j = i + 1; j < a.length; j++) { const r = a.filter((_, k) => k !== i && k !== j), x = a[i], y = a[j]; for (const [o, p, q, v] of [['+', x, y, x + y], ['−', x, y, x - y], ['−', y, x, y - x], ['×', x, y, x * y], ['÷', x, y, x / y], ['÷', y, x, y / x]]) { if (!isFinite(v)) continue; const z = S([...r, v], [...h, { a, i, j, t: `${f(p)} ${o} ${f(q)} = ${f(v)}` }]); if (z) return z; } } return null; }; A.step('Combine two numbers and put the result back.', A.arr('numbers', c, { noIdx: true })); A.step('A pair has six possible results: sum, two differences, product, and two quotients.', A.arr('numbers', c, { noIdx: true, hl: { 0: 'cur', 1: 'cur' } })); const r = S(c, []); if (!r) { const u = [...new Set(fin.map(f))].slice(0, 16); A.step(`All ${tried} sequences end with other numbers, for example these.`, A.arr('last numbers', u, { noIdx: true })); const b = fin.reduce((x, y) => (Math.abs(y - 24) < Math.abs(x - 24) ? y : x)); A.step(`Among the first ones, the closest is ${f(b)}.`, A.vars({ closest: f(b) })); A.step('24 is impossible.', A.text('Result', false, 'bad')); return; } r.forEach(s => A.step(`${s.t}.`, A.arr('numbers', s.a.map(f), { noIdx: true, hl: { [s.i]: 'ok', [s.j]: 'ok' } }))); A.step(`24 is reached, after ${tried} tested sequence${tried > 1 ? 's' : ''}.`, A.text('Result', true, 'ok'));
}
A.scenario('Whole numbers', '[4,1,8,7]', () => run([4, 1, 8, 7]));
A.scenario('Needs a fraction', '[3,3,8,8]', () => run([3, 3, 8, 8]));
A.scenario('Impossible', '[1,2,1,2]', () => run([1, 2, 1, 2]));
""",
        ),
    ],
)
