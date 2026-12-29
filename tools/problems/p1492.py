"""1492. The kth Factor of n"""

PROBLEM = dict(
    num=1492,
    slug='the-kth-factor-of-n',
    title='The kth Factor of n',
    diff='Medium',
    topic='Number Theory',
    spec=r"""
Return the `k`-th smallest factor of `n`, or -1 if there are fewer than `k`.

**Example**
```
n = 12, k = 3 → 3
n = 7, k = 2  → 7
n = 4, k = 4  → -1
```

**Constraints**
* `1 <= k <= n <= 1000`
""",
    test=r"""
static KthFactor solution;

TEST(examples) {
    expectEqual(3, solution.kthFactor(12, 3));
    expectEqual(7, solution.kthFactor(7, 2));
    expectEqual(-1, solution.kthFactor(4, 4));
    expectEqual(1, solution.kthFactor(1, 1));
    expectEqual(4, solution.kthFactor(16, 3));
    expectEqual(1000, solution.kthFactor(1000, 16));
    expectEqual(12, solution.kthFactor(12, 6));
}
""",
    versions=[
        dict(
            name='Test all numbers',
            idea='Count the factors from 1 to n.',
            approach=r"""
**Direct.** Between `n / 2` and `n` there is no factor, so half of the numbers and `n` itself would do as well.

* Time: **O(n)** — one division per number.
* Space: **O(1)**
""",
            code=r"""
class KthFactor {
public:
    int kthFactor(int n, int k) {
        for (int d = 1; d <= n; ++d)
            if (n % d == 0 && --k == 0) return d;
        return -1;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(n, k) {
  const F = []; A.step(`Test the numbers from 1 to ${n}.`, A.arr('factors', F, { noIdx: true })); for (let d = 1; d <= n; d++) { const o = n % d === 0; if (o) F.push(d); A.step(`${n} mod ${d} = ${n % d}${o ? ': factor' : ''}.`, A.arr('factors', F, { noIdx: true, hl: o ? { [F.length - 1]: 'ok' } : {} })); if (o && F.length === k) { A.step(`Factor number ${k}: ${d}.`, A.text('Result', d, 'ok')); return; } } A.step(`${n} has only ${F.length} factors.`, A.text('Result', -1, 'bad'));
}
A.scenario('Large factor', 'n = 12, k = 5', () => run(12, 5));
""",
        ),
        dict(
            name='Factors in pairs up to the root',
            idea='Below the square root, count the small factors; then go back and count their partners.',
            approach=r"""
**Pairs `d · (n / d)`.** The small factors come in rising order while `d` grows to `√n`. The large ones are their partners; for these to rise, `d` must fall again. A square root is its own partner and counts only once.

* Time: **O(√n)** — up and down once.
* Space: **O(1)**
""",
            code=r"""
class KthFactor {
public:
    int kthFactor(int n, int k) {
        int d = 1;
        for (; d * d < n; ++d)
            if (n % d == 0 && --k == 0) return d;
        if (d * d > n) --d;  // only an exact root is its own partner
        for (; d > 0; --d)
            if (n % d == 0 && --k == 0) return n / d;
        return -1;
    }
};
""",
            trace=r"""
function run(n, k) {
  const F = []; let d = 1; A.step(`Search factor number ${k} of ${n}.`, A.arr('factors', F, { noIdx: true })); const E = x => { A.step(`Factor number ${k}: ${x}.`, A.text('Result', x, 'ok')); }; for (; d * d < n; d++) { const o = n % d === 0; if (o) F.push(d); A.step(`Up, ${d}: ${o ? 'a factor' : 'no factor'}.`, A.arr('factors', F, { noIdx: true, hl: o ? { [F.length - 1]: 'ok' } : {} })); if (o && F.length === k) return E(d); } if (d * d > n) d--; for (; d > 0; d--) { const o = n % d === 0; if (o) F.push(n / d); A.step(`Down, ${d}: ${o ? `partner ${n / d}` : 'no factor'}.`, A.arr('factors', F, { noIdx: true, hl: o ? { [F.length - 1]: 'ok' } : {} })); if (o && F.length === k) return E(n / d); } A.step(`${n} has only ${F.length} factors.`, A.text('Result', -1, 'bad'));
}
A.scenario('Large factor', 'n = 12, k = 5', () => run(12, 5));
A.scenario('Square number', 'n = 16, k = 4', () => run(16, 4));
A.scenario('Too few factors', 'n = 4, k = 4', () => run(4, 4));
""",
        ),
    ],
)
