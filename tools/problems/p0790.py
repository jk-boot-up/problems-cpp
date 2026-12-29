"""790. Domino and Tromino Tiling"""

PROBLEM = dict(
    num=790,
    slug='domino-and-tromino-tiling',
    title='Domino and Tromino Tiling',
    diff='Medium',
    topic='1D DP',
    spec=r"""
Count the ways to tile a `2 × n` board with `2 × 1` dominoes and L-shaped trominoes (both may be rotated). Return the count modulo
`10^9 + 7`.

**Example**
```
n = 3 → 5,   n = 1 → 1
```

**Constraints**
* `1 <= n <= 1000`
""",
    test=r"""
static DominoTrominoTiling solution;

static void counts(int n, int expected) { expectEqual(expected, solution.numTilings(n)); }

TEST(countsTable) {
    counts(1, 1);
    counts(2, 2);
    counts(3, 5);
    counts(4, 11);
    counts(5, 24);
    counts(30, 312342182);
}
""",
    versions=[
        dict(
            name='Full and partial boards',
            idea='Count complete boards and boards with one cell sticking out.',
            approach=r"""
**Two states.** `full[i]` counts tilings of exactly `i` columns, `part[i]` those of `i` columns plus one more cell in the next column (for one fixed side). A full board ends with a vertical domino, two horizontal ones, or a tromino that closes a partial board on either side. A partial board ends with a tromino on a full one or a horizontal domino on a partial one.

* Time: **O(n)** — two sums per column.
* Space: **O(n)** — two tables.
""",
            code=r"""
class DominoTrominoTiling {
public:
    int numTilings(int n) {
        long long mod = 1'000'000'007;
        std::vector<long long> full(n + 1);
        std::vector<long long> part(n + 1);
        full[0] = full[1] = part[1] = 1;
        for (int i = 2; i <= n; ++i) {
            full[i] = (full[i - 1] + full[i - 2] + 2 * part[i - 2]) % mod;
            part[i] = (full[i - 1] + part[i - 1]) % mod;
        }
        return static_cast<int>(full[n]);
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(n) {
  const F = Array(n + 1).fill(''), P = Array(n + 1).fill(''); F[0] = F[1] = P[1] = 1; P[0] = 0; A.step('Begin with zero columns and one column.', A.arr('full', F, { hl: { 0: 'ok', 1: 'ok' } }), A.arr('part', P, { hl: { 0: 'ok', 1: 'ok' } })); for (let i = 2; i <= n; i++) { F[i] = F[i - 1] + F[i - 2] + 2 * P[i - 2]; A.step(`Full board with ${i} columns: ${F[i - 1]} + ${F[i - 2]} + 2 · ${P[i - 2]} = ${F[i]}.`, A.arr('full', F, { hl: { [i - 1]: 'sel', [i - 2]: 'sel', [i]: 'ok' } }), A.arr('part', P, { hl: { [i - 2]: 'sel' } })); if (i === n) break; P[i] = F[i - 1] + P[i - 1]; A.step(`Partial board: ${F[i - 1]} + ${P[i - 1]} = ${P[i]}.`, A.arr('full', F, { hl: { [i - 1]: 'sel' } }), A.arr('part', P, { hl: { [i - 1]: 'sel', [i]: 'ok' } })); } A.step(`${F[n]} tilings.`, A.text('Result', F[n], 'ok'));
}
A.scenario('Five columns', 'n = 5', () => run(5));
A.scenario('Three columns', 'n = 3', () => run(3));
""",
        ),
        dict(
            name='Linear recurrence',
            idea='Counting tilings of a 2×n board satisfies f(n) = 2·f(n−1) + f(n−3).',
            approach=r"""
**Recurrence.** Tracking full and half-filled boards leads to `f(n) = 2·f(n-1) + f(n-3)` with `f(0) = 1, f(1) = 1, f(2) = 2`. Compute it
iteratively modulo `10^9 + 7` using `long long`.

* Time: **O(n)** — one loop.
* Space: **O(n)** — the table (three values would also do).
""",
            code=r"""
class DominoTrominoTiling {
public:
    int numTilings(int n) {
        long long MOD = 1'000'000'007LL;
        std::vector<long long> f(std::max(3, n + 1));
        f[0] = 1;
        f[1] = 1;
        f[2] = 2;
        for (int i = 3; i <= n; ++i) f[i] = (2 * f[i - 1] + f[i - 3]) % MOD;
        return static_cast<int>(f[n]);
    }
};
""",
            trace=r"""
function run(n) {
  const f = [1, 1, 2];
  A.step('f(n) counts tilings of a 2 × n board. f(0) = 1 (empty board), f(1) = 1, f(2) = 2.', A.arr('f', f));
  for (let i = 3; i <= n; i++) { f.push(2 * f[i - 1] + f[i - 3]); A.step(`f(${i}) = 2 × f(${i - 1}) + f(${i - 3}) = 2 × ${f[i - 1]} + ${f[i - 3]} = ${f[i]}.`, A.arr('f', f, { hl: { [i]: 'ok', [i - 1]: 'sel', [i - 3]: 'alt' } })); }
  A.step(`${f[n]} tilings for n = ${n}.`, A.text('Result', f[n], 'ok'));
}
A.scenario('n = 6', 'board 2 × 6', () => run(6));
""",
        ),
    ],
)
