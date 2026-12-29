"""1931. Painting a Grid With Three Different Colors"""

PROBLEM = dict(
    num=1931,
    slug='painting-a-grid-with-three-different-colors',
    title='Painting a Grid With Three Different Colors',
    diff='Hard',
    topic='Multidimensional DP',
    spec=r"""
Colour every cell of an `m × n` grid red, green or blue so that neighbouring cells differ. Return the number of ways modulo `10^9 + 7`.

**Example**
```
m = 1, n = 1 → 3
m = 1, n = 2 → 6
m = 5, n = 5 → 580986
```

**Constraints**
* `1 <= m <= 5`, `1 <= n <= 1000`
""",
    test=r"""
static PaintGridThreeColors solution;

TEST(examples) {
    expectEqual(3, solution.colorTheGrid(1, 1));
    expectEqual(6, solution.colorTheGrid(1, 2));
    expectEqual(580986, solution.colorTheGrid(5, 5));
    expectEqual(18, solution.colorTheGrid(2, 2));
    expectEqual(246, solution.colorTheGrid(3, 3));
}
""",
    versions=[
        dict(
            name='Cell by cell with a profile',
            idea='Fill the grid in reading order and remember only the last m colours.',
            approach=r"""
**Broken profile.** Going down each column, a new cell must differ from the cell above (the last colour) and from the one to its left (the colour `m` cells ago). A map from the last `m` colours to the number of ways is enough.

* Time: **O(m · n · 3^m)** — up to three extensions for each profile and cell.
* Space: **O(3^m)** — the profiles.
""",
            code=r"""
class PaintGridThreeColors {
public:
    int colorTheGrid(int m, int n) {
        int size = static_cast<int>(std::pow(3, m)), mod = 1'000'000'007;
        std::vector<long long> ways(size);  // index: last m colours in base 3, newest digit last
        ways[0] = 1;
        for (int cell = 0; cell < m * n; ++cell) {
            std::vector<long long> next(size);
            for (int p = 0; p < size; ++p) {
                if (ways[p] == 0) continue;
                int above = p % 3, left = p / (size / 3);
                for (int color = 0; color < 3; ++color) {
                    if ((cell % m > 0 && color == above) || (cell >= m && color == left)) continue;
                    int q = p % (size / 3) * 3 + color;
                    next[q] = (next[q] + ways[p]) % mod;
                }
            }
            ways = std::move(next);
        }
        long long total = 0;
        for (long long w : ways) total += w;
        return static_cast<int>(total % mod);
    }
};
""",
            tc='exp',
            sc='exp',
            trace=r"""
function run(m, n) {
  let W = { '': 1 }; A.step('Fill the cells column by column. Remember the last colours only.', A.vars({ cells: m * n })); for (let c = 0; c < m * n; c++) { const N = {}; for (const [p, w] of Object.entries(W)) for (const x of 'RGB') { if (c % m && p.at(-1) === x) continue; if (c >= m && p[0] === x) continue; const q = (p + x).slice(-m); N[q] = (N[q] || 0) + w; } W = N; const g = [...Array(m)].map((_, r) => [...Array(n)].map((_, k) => (k * m + r < c ? '✓' : k * m + r === c ? '?' : ''))); A.step(`Cell (${c % m}, ${Math.floor(c / m)}): it must differ from ${[c % m ? 'the one above' : '', c >= m ? 'the one on the left' : ''].filter(Boolean).join(' and ') || 'nothing yet'}.`, A.grid('grid', g, { hl: { [`${c % m},${Math.floor(c / m)}`]: 'cur' } }), A.map('ways by last colours', W)); } const t = Object.values(W).reduce((a, b) => a + b); A.step(`${t} ways.`, A.text('Result', t, 'ok'));
}
A.scenario('Two rows', '2 × 3', () => run(2, 3));
""",
        ),
        dict(
            name='One column at a time',
            idea='Only the colours of the previous column matter; there are at most 48 valid columns.',
            approach=r"""
**Column states.** Write a column as a number with `m` digits in base 3 and keep those without equal neighbours: `3 · 2^(m-1)`. Find once which pairs of columns differ in every row. `ways[s]` counts the grids that end with column `s`; the next column adds up all compatible states.

* Time: **O(n · C²)** — `C` is the number of valid columns, at most 48.
* Space: **O(C²)** — the compatible pairs.
""",
            code=r"""
class PaintGridThreeColors {
public:
    int colorTheGrid(int m, int n) {
        std::vector<std::vector<int>> columns;
        std::vector<int> columnCopy(m);
        build(columnCopy, 0, columns);
        int c = std::ssize(columns);
        std::vector<std::vector<bool>> fits(c, std::vector<bool>(c));
        for (int a = 0; a < c; ++a) {
            for (int b = 0; b < c; ++b) {
                fits[a][b] = true;
                for (int r = 0; r < m; ++r) fits[a][b] = fits[a][b] && (columns[a][r] != columns[b][r]);
            }
        }
        std::vector<long long> ways(c, 1);
        for (int column = 1; column < n; ++column) {
            std::vector<long long> next(c);
            for (int a = 0; a < c; ++a) {
                for (int b = 0; b < c; ++b)
                    if (fits[a][b]) next[a] += ways[b];
                next[a] %= 1'000'000'007;
            }
            ways = std::move(next);
        }
        long long total = 0;
        for (long long w : ways) total += w;
        return static_cast<int>(total % 1'000'000'007);
    }

private:
    void build(std::vector<int>& column, int r, std::vector<std::vector<int>>& out) {
        if (r == std::ssize(column)) {
            out.push_back(column);
            return;
        }
        for (int color = 0; color < 3; ++color) {
            if (r > 0 && column[r - 1] == color) continue;
            column[r] = color;
            build(column, r + 1, out);
        }
    }
};
""",
            trace=r"""
function run(m, n) {
  const S = []; (function f(c) { if (c.length === m) { S.push(c.join('')); return; } for (const x of 'RGB') if (c.at(-1) !== x) f([...c, x]); })([]); const ok = (a, b) => [...a].every((x, i) => x !== b[i]); A.step(`${S.length} columns of height ${m} have no equal neighbours (read from top to bottom).`, A.arr('columns', S, { noIdx: true })); const x = S.map((_, i) => i).filter(i => ok(S[0], S[i])); A.step(`Next to ${S[0]}, only ${x.map(i => S[i]).join(', ')} can stand.`, A.arr('columns', S, { noIdx: true, hl: { 0: 'cur', ...Object.fromEntries(x.map(i => [i, 'ok'])) } })); let w = S.map(() => 1); A.step('One column: each state has one way.', A.arr('columns', S, { noIdx: true }), A.arr('ways', w, { noIdx: true })); for (let k = 2; k <= n; k++) { w = S.map(a => S.reduce((t, b, j) => t + (ok(a, b) ? w[j] : 0), 0)); A.step(`${k} columns: add up the ways of all fitting columns.`, A.arr('columns', S, { noIdx: true }), A.arr('ways', w, { noIdx: true }), A.vars({ total: w.reduce((a, b) => a + b) })); } const t = w.reduce((a, b) => a + b); A.step(`${t} ways.`, A.text('Result', t, 'ok'));
}
A.scenario('Two rows', '2 × 4', () => run(2, 4));
A.scenario('Three rows', '3 × 3', () => run(3, 3));
""",
        ),
    ],
)
