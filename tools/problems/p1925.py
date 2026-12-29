"""1925. Count Square Sum Triples"""

PROBLEM = dict(
    num=1925,
    slug='count-square-sum-triples',
    title='Count Square Sum Triples',
    diff='Easy',
    topic='Math',
    spec=r"""
Return the number of triples `(a, b, c)` with `1 <= a, b, c <= n` and `a² + b² = c²`. `(3, 4, 5)` and `(4, 3, 5)` are different.

**Example**
```
n = 5  → 2
n = 10 → 4
```

**Constraints**
* `1 <= n <= 250`
""",
    test=r"""
static CountSquareTriples solution;

TEST(examples) {
    expectEqual(2, solution.countTriples(5));
    expectEqual(4, solution.countTriples(10));
    expectEqual(0, solution.countTriples(4));
    expectEqual(8, solution.countTriples(15));
    expectEqual(330, solution.countTriples(250));
}
""",
    versions=[
        dict(
            name='Two pointers for each c',
            idea='For every c, find the pairs with the right sum like in a sorted array.',
            approach=r"""
**Integers only.** For fixed `c`, start with `a = 1` and `b = c - 1`. If the sum of squares is too small, raise `a`; if too large, lower `b`; if equal, count two triples and move both.

* Time: **O(n²)** — a linear scan per `c`.
* Space: **O(1)**
""",
            code=r"""
class CountSquareTriples {
public:
    int countTriples(int n) {
        int count = 0;
        for (int c = 1; c <= n; ++c) {
            for (int a = 1, b = c - 1; a < b;) {
                int difference = a * a + b * b - c * c;
                if (difference == 0) count += 2;
                if (difference <= 0) ++a;
                if (difference >= 0) --b;
            }
        }
        return count;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(lo, n) {
  let k = 0; A.step('For each c, close in on a² + b² = c² from both sides.', A.vars({ n })); for (let c = lo; c <= n; c++) { let a = 1, b = c - 1; const L = [...Array(c - 1).keys()].map(i => i + 1); while (a < b) { const d = a * a + b * b - c * c; if (!d) k += 2; A.step(`c = ${c}: ${a}² + ${b}² = ${a * a + b * b}, ${d < 0 ? `less than ${c * c}: raise a` : d > 0 ? `more than ${c * c}: lower b` : 'exactly right, count two'}.`, A.arr('sides', L, { noIdx: true, hl: { [a - 1]: d ? 'cur' : 'ok', [b - 1]: d ? 'alt' : 'ok' } }), A.vars({ count: k })); if (d <= 0) a++; if (d >= 0) b--; } } A.step(`${k} triples with c from ${lo} to ${n}.`, A.text('Result', k, 'ok'));
}
A.scenario('Hypotenuse 5', 'c = 4 and 5', () => run(4, 5));
A.scenario('Hypotenuse 10', 'c = 10', () => run(10, 10));
""",
        ),
        dict(
            name='Compute c from a and b',
            idea='For each pair of sides, check whether the root of the sum of squares is a whole number.',
            approach=r"""
**Two loops.** Take `a < b` only (equal sides are impossible, as √2 is irrational) and count each hit twice. The rounded root is checked by squaring it again.

* Time: **O(n²)** — all pairs.
* Space: **O(1)**
""",
            code=r"""
class CountSquareTriples {
public:
    int countTriples(int n) {
        int count = 0;
        for (int a = 1; a <= n; ++a) {
            for (int b = a + 1; a * a + b * b <= n * n; ++b) {
                int c = static_cast<int>(std::llround(std::sqrt(a * a + b * b)));
                if (c * c == a * a + b * b) count += 2;
            }
        }
        return count;
    }
};
""",
            trace=r"""
function run(n) {
  let c = 0; const F = []; A.step(`Try all sides a < b with a² + b² ≤ ${n}².`, A.vars({ n })); for (let a = 1; a <= n; a++) { const B = []; let h = -1, z = 0; for (let b = a + 1; a * a + b * b <= n * n; b++) { B.push(b); const r = Math.round(Math.sqrt(a * a + b * b)); if (r * r === a * a + b * b) { h = b; z = r; c += 2; F.push(`${a}, ${b}, ${r}`); } } if (!B.length) break; A.step(h > 0 ? `a = ${a}: with b = ${h}, c = ${z} is a whole number. Count it twice.` : `a = ${a}: no b gives a whole number.`, A.arr('b', B, { noIdx: true, hl: { [B.indexOf(h)]: 'ok' } }), A.arr('found', F, { noIdx: true }), A.vars({ count: c })); } A.step(`${c} triples.`, A.text('Result', c, 'ok'));
}
A.scenario('Small limit', 'n = 10', () => run(10));
A.scenario('More triples', 'n = 15', () => run(15));
""",
        ),
    ],
)
