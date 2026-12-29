"""118. Pascal's Triangle"""

PROBLEM = dict(
    num=118,
    slug='pascals-triangle',
    title="Pascal's Triangle",
    diff='Easy',
    topic='1D DP',
    spec=r"""
Return the first `numRows` rows of Pascal's triangle.

**Example**
```
numRows = 5 → [[1],[1,1],[1,2,1],[1,3,3,1],[1,4,6,4,1]]
```

**Constraints**
* `1 <= numRows <= 30`
""",
    test=r"""
static PascalsTriangle solution;

TEST(five) { expectEqual({{1}, {1, 1}, {1, 2, 1}, {1, 3, 3, 1}, {1, 4, 6, 4, 1}}, solution.generate(5)); }

TEST(one) { expectEqual({{1}}, solution.generate(1)); }
""",
    versions=[
        dict(
            name='Row by row',
            idea='Each inner value is the sum of the two values above it; every row starts and ends with 1.',
            approach=r"""
**Build from the previous row.** Row `i` has `i + 1` values: 1 at both ends, `prev[j-1] + prev[j]` in between.

* Time: **O(n²)** — n rows of up to n values.
* Space: **O(1)** — apart from the output.
""",
            code=r"""
class PascalsTriangle {
public:
    std::vector<std::vector<int>> generate(int numRows) {
        std::vector<std::vector<int>> rows;
        for (int i = 0; i < numRows; ++i) {
            std::vector<int> row;
            for (int j = 0; j <= i; ++j) {
                row.push_back(j == 0 || j == i ? 1 : rows[i - 1][j - 1] + rows[i - 1][j]);
            }
            rows.push_back(std::move(row));
        }
        return rows;
    }
};
""",
            trace=r"""
function run(n) {
  const g = [...Array(n)].map(() => new Array(n).fill(''));
  for (let i = 0; i < n; i++) for (let j = 0; j <= i; j++) {
    g[i][j] = j === 0 || j === i ? 1 : g[i - 1][j - 1] + g[i - 1][j];
    A.step(j === 0 || j === i ? `Row ${i}: the edge value is 1.` : `Row ${i}, position ${j}: ${g[i - 1][j - 1]} + ${g[i - 1][j]} = ${g[i][j]}.`, A.grid('triangle', g, { hl: { [`${i},${j}`]: 'cur', ...(j && j < i ? { [`${i - 1},${j - 1}`]: 'sel', [`${i - 1},${j}`]: 'sel' } : {}) } }));
  }
}
A.scenario('Five rows', 'numRows = 5', () => run(5));
""",
        ),
        dict(
            name='Direct formula',
            idea='Compute each entry from its left neighbour in the same row.',
            approach=r"""
**Binomial coefficients.** Entry `k` in row `n` is `C(n, k)`, and `C(n, k) = C(n, k-1) · (n - k + 1) / k`. The division always comes out even. No previous row is needed, so a single row can also be computed alone.

* Time: **O(n²)** — one step per entry.
* Space: **O(1)** — besides the result.
""",
            code=r"""
class PascalsTriangle {
public:
    std::vector<std::vector<int>> generate(int numRows) {
        std::vector<std::vector<int>> triangle;
        for (int n = 0; n < numRows; ++n) {
            std::vector<int> row = {1};
            long long value = 1;
            for (int k = 1; k <= n; ++k) {
                value = value * (n - k + 1) / k;
                row.push_back(static_cast<int>(value));
            }
            triangle.push_back(std::move(row));
        }
        return triangle;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(m) {
  const T = []; A.step('Each row begins with 1.', A.vars({ rows: m })); for (let n = 0; n < m; n++) { const r = [1]; T.push(r); let v = 1; const M = () => A.map('triangle', Object.fromEntries(T.map((q, i) => [i, q.join('  ')])), { hl: String(n) }); if (!n) A.step('Row 0 is complete.', M()); for (let k = 1; k <= n; k++) { const w = v * (n - k + 1) / k; r.push(w); A.step(`Row ${n}, entry ${k}: ${v} · ${n - k + 1} / ${k} = ${w}.`, A.arr(`row ${n}`, r, { hl: { [k - 1]: 'sel', [k]: 'ok' } }), M()); v = w; } } A.step(`${m} rows.`, A.arr('Result', T.map(r => `[${r}]`), { noIdx: true }));
}
A.scenario('Five rows', 'numRows = 5', () => run(5));
""",
        ),
    ],
)
