"""375. Guess Number Higher or Lower II"""

PROBLEM = dict(
    num=375,
    slug='guess-number-higher-or-lower-ii',
    title='Guess Number Higher or Lower II',
    diff='Medium',
    topic='Multidimensional DP',
    spec=r"""
A number from `1` to `n` is to be guessed. Each wrong guess `x` costs `x`, and you learn whether the number is higher or lower. Return the amount of money that is enough in every case.

**Example**
```
n = 10 → 16
n = 1  → 0
n = 2  → 1
```

**Constraints**
* `1 <= n <= 200`
""",
    test=r"""
static GuessNumberTwo solution;

TEST(examples) {
    expectEqual(16, solution.getMoneyAmount(10));
    expectEqual(0, solution.getMoneyAmount(1));
    expectEqual(1, solution.getMoneyAmount(2));
    expectEqual(10, solution.getMoneyAmount(7));
}
""",
    versions=[
        dict(
            name='Plain recursion',
            idea='Try each guess and solve both sides again every time.',
            approach=r"""
**Definition as code.** Shows the rule directly; the same intervals are solved over and over.

* Time: **O(3^n)** — without a memory, the number of calls triples with each additional number.
* Space: **O(n)** — recursion depth.
""",
            code=r"""
class GuessNumberTwo {
public:
    int getMoneyAmount(int n) { return cost(1, n); }

private:
    int cost(int lo, int hi) {
        if (lo >= hi) return 0;
        int best = INT_MAX;
        for (int x = lo; x < hi; ++x) best = std::min(best, x + std::max(cost(lo, x - 1), cost(x + 1, hi)));
        return best;
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(n) {
  let c = 0; A.step(`Guess a number from 1 to ${n}.`, A.arr('numbers', [...Array(n).keys()].map(i => i + 1), { noIdx: true })); const f = (l, h, d) => { if (l >= h) return 0; c++; let b = Infinity, y = 0; for (let x = l; x < h; x++) { const v = x + Math.max(f(l, x - 1, d + 1), f(x + 1, h, d + 1)); if (v < b) { b = v; y = x; } } A.step(`${l} to ${h}: best guess ${y}, worst case ${b}.`, A.arr('numbers', [...Array(n).keys()].map(i => i + 1), { noIdx: true, range: [l - 1, h - 1], hl: { [y - 1]: 'cur' } }), A.vars({ depth: d, 'solved intervals': c })); return b; }; const r = f(1, n, 0); A.step(`${r} is enough.`, A.text('Result', r, 'ok'));
}
A.scenario('Four numbers', 'n = 4', () => run(4));
""",
        ),
        dict(
            name='Cheapest worst case per interval',
            idea='For each interval, choose the guess whose worst case costs the least.',
            approach=r"""
**Minimax interval DP.** With the numbers `lo … hi` left and the guess `x`, the worst case costs `x` plus the larger one of both remaining parts. Take the best `x`. The largest number of an interval never needs to be guessed, except when it is the only one, which is free.

* Time: **O(n³)** — `n²` intervals with up to `n` guesses.
* Space: **O(n²)** — the table.
""",
            code=r"""
class GuessNumberTwo {
public:
    int getMoneyAmount(int n) {
        std::vector<std::vector<int>> cost(n + 2, std::vector<int>(n + 2));
        for (int lo = n - 1; lo > 0; --lo) {
            for (int hi = lo + 1; hi <= n; ++hi) {
                cost[lo][hi] = INT_MAX;
                for (int x = lo; x < hi; ++x)
                    cost[lo][hi] = std::min(cost[lo][hi], x + std::max(cost[lo][x - 1], cost[x + 1][hi]));
            }
        }
        return cost[1][n];
    }
};
""",
            trace=r"""
function run(n) {
  const C = [...Array(n + 2)].map(() => new Array(n + 2).fill(0)), S = () => C.slice(1, n + 1).map((r, i) => r.slice(1, n + 1).map((x, j) => (j < i ? '' : x))); A.step('Row: lowest, column: highest possible number (both start at 1). One number alone is free.', A.grid('cost', S())); for (let l = n - 1; l; l--) for (let h = l + 1; h <= n; h++) { let b = Infinity, y = 0; for (let x = l; x < h; x++) { const c = x + Math.max(C[l][x - 1], C[x + 1][h]); if (c < b) { b = c; y = x; } } C[l][h] = b; A.step(`${l} to ${h}: guess ${y}. Lower costs ${C[l][y - 1]}, higher ${C[y + 1][h]}, so ${y} + ${Math.max(C[l][y - 1], C[y + 1][h])} = ${b}.`, A.arr('numbers', [...Array(n).keys()].map(i => i + 1), { noIdx: true, range: [l - 1, h - 1], hl: { [y - 1]: 'cur' } }), A.grid('cost', S(), { hl: { [`${l - 1},${h - 1}`]: 'ok' } })); } A.step(`${C[1][n]} is enough.`, A.text('Result', C[1][n], 'ok'));
}
A.scenario('Six numbers', 'n = 6', () => run(6));
A.scenario('Four numbers', 'n = 4', () => run(4));
""",
        ),
    ],
)
