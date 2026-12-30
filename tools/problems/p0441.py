"""441. Arranging Coins"""

PROBLEM = dict(
    num=441,
    slug='arranging-coins',
    title='Arranging Coins',
    diff='Easy',
    topic='Math',
    spec=r"""
Build a staircase from `n` coins in which row `i` has `i` coins. Return the number of complete rows.

**Example**
```
5 → 2
8 → 3
```

**Constraints**
* `1 <= n <= 2^31 - 1`
""",
    test=r"""
static ArrangingCoins solution;

TEST(examples) {
    expectEqual(2, solution.arrangeCoins(5));
    expectEqual(3, solution.arrangeCoins(8));
    expectEqual(1, solution.arrangeCoins(1));
    expectEqual(65535, solution.arrangeCoins(2147483647));
    expectEqual(4, solution.arrangeCoins(10));
}
""",
    versions=[
        dict(
            name='Build row by row',
            idea='Take away 1, 2, 3 … coins as long as possible.',
            approach=r"""
**Simulation.** Subtract the size of the next row while enough coins are left.

* Time: **O(√n)** — the number of rows.
* Space: **O(1)**
""",
            code=r"""
class ArrangingCoins {
public:
    int arrangeCoins(int n) {
        int row = 0;
        while (n > row) n -= ++row;
        return row;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(n) {
  let k = 0; const R = []; A.step(`Start with ${n} coins.`, A.vars({ coins: n })); while (n > k) { n -= ++k; R.push(k); A.step(`Row ${k} uses ${k} coin${k > 1 ? 's' : ''}; ${n} left.`, A.arr('rows', R, { hl: { [k - 1]: 'ok' }, noIdx: true }), A.vars({ coins: n })); } A.step(`Row ${k + 1} is not possible. ${k} complete rows.`, A.text('Result', k, 'ok'));
}
A.scenario('Coins left over', 'n = 8', () => run(8));
""",
        ),
        dict(
            name='Binary search',
            idea='The number of needed coins grows with k, so search for the last k that fits.',
            approach=r"""
**Search the answer.** Halve the range of `k` and compare `k(k + 1) / 2` with `n`, using `long long`.

* Time: **O(log n)** — halving.
* Space: **O(1)**
""",
            code=r"""
class ArrangingCoins {
public:
    int arrangeCoins(int n) {
        long long lo = 1, hi = n;
        while (lo < hi) {
            long long mid = lo + (hi - lo + 1) / 2;
            if (mid * (mid + 1) / 2 <= n) lo = mid;
            else hi = mid - 1;
        }
        return static_cast<int>(lo);
    }
};
""",
            tc='logn',
            sc='1',
            trace=r"""
function run(n) {
  let l = 1, h = n; const a = [...Array(n).keys()].map(i => i + 1); A.step('Search the last k whose staircase fits.', A.arr('k', a, { noIdx: true })); while (l < h) { const m = (l + h + 1) >> 1, c = m * (m + 1) / 2, ok = c <= n; A.step(`k = ${m} needs ${c} coins: ${ok ? 'fits' : 'too many'}.`, A.arr('k', a, { noIdx: true, range: [l - 1, h - 1], hl: { [m - 1]: ok ? 'ok' : 'bad' } })); if (ok) l = m; else h = m - 1; } A.step(`${l} complete rows.`, A.text('Result', l, 'ok'));
}
A.scenario('Coins left over', 'n = 8', () => run(8));
""",
        ),
        dict(
            name='Solve the quadratic equation',
            idea='k complete rows need k(k + 1)/2 coins, so k follows from a square root.',
            approach=r"""
**Closed form.** The largest `k` with `k(k + 1) / 2 <= n` is `(√(8n + 1) - 1) / 2`, rounded down. `double` is exact enough for this range.

* Time: **O(1)** — one square root.
* Space: **O(1)**
""",
            code=r"""
class ArrangingCoins {
public:
    int arrangeCoins(int n) { return static_cast<int>((std::sqrt(8.0 * n + 1) - 1) / 2); }
};
""",
            trace=r"""
function run(n) {
  A.step(`Find the largest k with k(k + 1)/2 ≤ ${n}.`, A.vars({ n })); const r = Math.sqrt(8 * n + 1); A.step(`√(8 · ${n} + 1) = √${8 * n + 1} ≈ ${r.toFixed(2)}.`, A.vars({ root: r.toFixed(2) })); const k = Math.floor((r - 1) / 2); A.step(`(${r.toFixed(2)} − 1) / 2 ≈ ${((r - 1) / 2).toFixed(2)}, rounded down: ${k}.`, A.vars({ k })); const l = n - k * (k + 1) / 2, R = [...Array(k + (l ? 1 : 0)).keys()].map(i => [...Array(k + 1).keys()].map(j => (j < (i < k ? i + 1 : l) ? '●' : ''))); A.step(`The staircase: ${k} complete rows${l ? ` and ${l} coin${l > 1 ? 's' : ''} left over` : ''}.`, A.grid('coins', R, { hl: Object.fromEntries(R.flatMap((x, i) => x.map((c, j) => [`${i},${j}`, c ? (i < k ? 'ok' : 'bad') : '']))) })); A.step(`${k} complete rows.`, A.text('Result', k, 'ok'));
}
A.scenario('Coins left over', 'n = 8', () => run(8));
A.scenario('Exact staircase', 'n = 10', () => run(10));
""",
        ),
    ],
)
