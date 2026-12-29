"""279. Perfect Squares"""

PROBLEM = dict(
    num=279,
    slug='perfect-squares',
    title='Perfect Squares',
    diff='Medium',
    topic='1D DP',
    spec=r"""
Return the least number of perfect squares (`1, 4, 9, 16, …`) that sum to `n`.

**Example**
```
12 → 3 (4 + 4 + 4),   13 → 2 (4 + 9)
```

**Constraints**
* `1 <= n <= 10^4`
""",
    test=r"""
static PerfectSquares solution;

static void counts(int n, int expected) { expectEqual(expected, solution.numSquares(n)); }

TEST(countsTable) {
    counts(12, 3);
    counts(13, 2);
    counts(1, 1);
    counts(16, 1);
    counts(7, 4);
}
""",
    versions=[
        dict(
            name='Recursion',
            idea='Subtract each possible square and solve the rest.',
            approach=r"""
**Direct translation.** The number of squares for `n` is 1 plus the smallest result for `n - s·s`. The same rests are solved again and again.

* Time: **O(√nⁿ)** — an upper bound; up to `√n` calls per level.
* Space: **O(n)** — recursion depth, if only ones are subtracted.
""",
            code=r"""
class PerfectSquares {
public:
    int numSquares(int n) {
        if (n == 0) return 0;
        int best = n;
        for (int s = 1; s * s <= n; ++s) best = std::min(best, 1 + numSquares(n - s * s));
        return best;
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(n) {
  let c = 0; const C = {}, B = {}, Q = [], b = x => { if (x in B) return B[x]; if (!x) return (B[x] = []); let r = null; for (let s = 1; s * s <= x; s++) { const y = b(x - s * s); if (!r || y.length + 1 < r.length) r = [s * s, ...y]; } return (B[x] = r); }; const f = x => { c++; C[x] = (C[x] || 0) + 1; for (let s = 1; s * s <= x; s++) f(x - s * s); }; f(n); A.step(`Which squares can be subtracted from ${n}?`, A.vars({ n })); for (let x = 1; x <= n; x++) { const O = []; for (let s = 1; s * s <= x; s++) O.push(`${s * s} + rest ${x - s * s}`); A.step(`Rest ${x} is solved ${C[x] || 0} time${C[x] === 1 ? '' : 's'}: best ${b(x).join(' + ')}.`, A.arr('choices', O, { noIdx: true }), A.vars({ rest: x, squares: b(x).length })); } A.step(`${c} calls in total.`, A.vars({ calls: c })); A.step(`${n} = ${b(n).join(' + ')}.`, A.text('Result', b(n).length, 'ok'));
}
A.scenario('Large square is not best', 'n = 12', () => run(12));
""",
        ),
        dict(
            name='DP over amounts',
            idea='dp[n] = 1 + min over squares s ≤ n of dp[n − s]: the last square used, plus the best way to make the rest.',
            approach=r"""
**Coin change with square coins.** `dp[0] = 0`; for each `i`, try every square `j² <= i`: `dp[i] = min(dp[i], dp[i - j²] + 1)`.

* Time: **O(n·√n)** — √n squares for each amount.
* Space: **O(n)** — the dp array.
""",
            code=r"""
class PerfectSquares {
public:
    int numSquares(int n) {
        std::vector<int> dp(n + 1);
        for (int i = 1; i <= n; ++i) {
            dp[i] = INT_MAX;
            for (int j = 1; j * j <= i; ++j) dp[i] = std::min(dp[i], dp[i - j * j] + 1);
        }
        return dp[n];
    }
};
""",
            trace=r"""
function run(n) {
  const dp = [0];
  A.step('dp[i] is the fewest squares adding up to i. dp[0] = 0.', A.arr('dp', dp));
  for (let i = 1; i <= n; i++) {
    let best = Infinity, via = 0;
    for (let j = 1; j * j <= i; j++) if (dp[i - j * j] + 1 < best) { best = dp[i - j * j] + 1; via = j * j; }
    dp.push(best);
    A.step(`dp[${i}]: the best last square is ${via}, so 1 + dp[${i - via}] = ${best}.`, A.arr('dp', dp, { hl: { [i]: 'ok', [i - via]: 'sel' } }));
  }
  A.step(`${n} needs ${dp[n]} square${dp[n] > 1 ? 's' : ''}.`, A.text('Result', dp[n], 'ok'));
}
A.scenario('n = 12', '4 + 4 + 4', () => run(12));
""",
        ),
        dict(
            name='Theorem of Lagrange',
            idea='Four squares are always enough, so test the cases 1, 2 and 4 directly.',
            approach=r"""
**Number theory.** Every number is the sum of at most four squares. Exactly four are needed only for numbers of the form `4ᵃ · (8b + 7)`. A square needs one, and a sum of two squares can be found by trying the first one. Everything else needs three.

* Time: **O(√n)** — trying one square; the class shown in the chart is the next larger one.
* Space: **O(1)**
""",
            code=r"""
class PerfectSquares {
public:
    int numSquares(int n) {
        if (isSquare(n)) return 1;
        int rest = n;
        while (rest % 4 == 0) rest /= 4;
        if (rest % 8 == 7) return 4;
        for (int s = 1; s * s <= n; ++s)
            if (isSquare(n - s * s)) return 2;
        return 3;
    }

private:
    bool isSquare(int x) {
        int root = static_cast<int>(std::sqrt(x));
        return root * root == x;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(n) {
  const q = x => Number.isInteger(Math.sqrt(x)); A.step(`At most four squares are needed for ${n}.`, A.vars({ n })); if (q(n)) { A.step(`${n} is ${Math.sqrt(n)}².`, A.vars({ root: Math.sqrt(n) })); A.step('One square.', A.text('Result', 1, 'ok')); return; } A.step(`${n} is no square.`, A.vars({ root: Math.sqrt(n).toFixed(3) })); let r = n; while (r % 4 === 0) { r /= 4; A.step(`Divide by 4: ${r}.`, A.vars({ rest: r })); } A.step(`${r} mod 8 = ${r % 8}${r % 8 === 7 ? ': four squares are necessary' : ': fewer than four are enough'}.`, A.vars({ rest: r, 'mod 8': r % 8 })); if (r % 8 === 7) { A.step('Four squares.', A.text('Result', 4, 'ok')); return; } for (let s = 1; s * s <= n; s++) { const o = q(n - s * s); A.step(`${n} - ${s * s} = ${n - s * s}: ${o ? 'a square' : 'no square'}.`, A.vars({ first: s * s, second: n - s * s })); if (o) { A.step('Two squares.', A.text('Result', 2, 'ok')); return; } } A.step('Only three is left.', A.text('Result', 3, 'ok'));
}
A.scenario('Three squares', 'n = 12', () => run(12));
A.scenario('Two squares', 'n = 13', () => run(13));
A.scenario('Four squares', 'n = 28', () => run(28));
""",
        ),
    ],
)
