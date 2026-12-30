"""1337. The K Weakest Rows in a Matrix"""

PROBLEM = dict(
    num=1337,
    slug='the-k-weakest-rows-in-a-matrix',
    title='The K Weakest Rows in a Matrix',
    diff='Easy',
    topic='Binary Search',
    spec=r"""
Each row of a binary matrix has its soldiers (`1`) before its civilians (`0`). Row `i` is weaker than row `j` if it has fewer soldiers,
or the same number and `i < j`. Return the indices of the `k` weakest rows, weakest first.

**Example**
```
[[1,1,0,0,0],
 [1,1,1,1,0],
 [1,0,0,0,0],
 [1,1,0,0,0],
 [1,1,1,1,1]], k = 3 → [2,0,3]
```

**Constraints**
* `2 <= m, n <= 100`, `1 <= k <= m`
""",
    test=r"""
static KWeakestRows solution;

TEST(examples) {
    expectEqual({2, 0, 3},
                solution.kWeakestRows(
                    {{1, 1, 0, 0, 0}, {1, 1, 1, 1, 0}, {1, 0, 0, 0, 0}, {1, 1, 0, 0, 0}, {1, 1, 1, 1, 1}}, 3));
    expectEqual({0, 2}, solution.kWeakestRows({{1, 0, 0, 0}, {1, 1, 1, 1}, {1, 0, 0, 0}, {1, 0, 0, 0}}, 2));
    expectEqual({1, 0}, solution.kWeakestRows({{1, 1}, {0, 0}}, 2));
}
""",
    versions=[
        dict(
            name='Binary search counts + sort',
            idea='Soldiers (1s) come first in each row, so binary search counts them; then sort rows by (count, index).',
            approach=r"""
**Count, then order.** Binary search each row for the first `0`; its index is the soldier count. Encode each row as `count * m + index`
so a plain integer sort orders by count, then by index, and take the first `k`.

* Time: **O(m log n + m log m)** — one binary search per row, then sorting the rows.
* Space: **O(m)** — one entry per row.
""",
            code=r"""
class KWeakestRows {
public:
    std::vector<int> kWeakestRows(const std::vector<std::vector<int>>& mat, int k) {
        int m = std::ssize(mat);
        std::vector<int> key(m);
        for (int i = 0; i < m; ++i) key[i] = soldiers(mat[i]) * m + i;
        std::sort(key.begin(), key.end());
        std::vector<int> out(k);
        for (int i = 0; i < k; ++i) out[i] = key[i] % m;
        return out;
    }

private:
    int soldiers(const std::vector<int>& row) {
        int lo = 0, hi = std::ssize(row);
        while (lo < hi) {
            int mid = std::midpoint(lo, hi);
            if (row[mid] == 1) lo = mid + 1;
            else hi = mid;
        }
        return lo;
    }
};
""",
            trace=r"""
function run(mat, k) {
  const m = mat.length, cnt = [];
  A.step('Each row starts with its soldiers. Binary search for the first civilian to count them.', A.grid('matrix', mat));
  mat.forEach((row, i) => { let lo = 0, hi = row.length; while (lo < hi) { const mid = (lo + hi) >> 1; if (row[mid]) lo = mid + 1; else hi = mid; } cnt.push(lo); A.step(`Row ${i}: ${lo} soldier${lo === 1 ? '' : 's'}.`, A.grid('matrix', mat, { hl: Object.fromEntries(row.map((_, c) => [`${i},${c}`, c < lo ? 'cur' : 'dim'])) }), A.arr('soldiers', cnt)); });
  const order = [...Array(m).keys()].sort((a, b) => cnt[a] - cnt[b] || a - b);
  A.step(`Sort rows by (soldiers, index): [${order}]. Take the first ${k}.`, A.arr('weakest first', order, { hl: Object.fromEntries(order.slice(0, k).map((_, i) => [i, 'ok'])) }), A.text('Result', `[${order.slice(0, k)}]`, 'ok'));
}
A.scenario('Example', 'k = 3', () => run([[1, 1, 0, 0, 0], [1, 1, 1, 1, 0], [1, 0, 0, 0, 0], [1, 1, 0, 0, 0], [1, 1, 1, 1, 1]], 3));
""",
        ),
        dict(
            name='Column by column',
            idea='Rows whose ones end early are found first.',
            approach=r"""
**Without sorting.** All ones stand in front. Go through the columns from left to right: a row is weaker if its first 0 comes earlier. In each column, the rows are read from top to bottom, which gives the correct order for equal rows. Rows without a 0 come last. The search can end after `k` rows.

* Time: **O(m · n)** — up to all cells.
* Space: **O(1)** — besides the result.
""",
            code=r"""
class KWeakestRows {
public:
    std::vector<int> kWeakestRows(const std::vector<std::vector<int>>& mat, int k) {
        std::vector<int> out(k);
        int found = 0, n = std::ssize(mat[0]);
        for (int c = 0; c <= n; ++c) {
            for (int r = 0; r < std::ssize(mat) && found < k; ++r) {
                bool endsHere = (c == n || mat[r][c] == 0) && (c == 0 || mat[r][c - 1] == 1);
                if (endsHere) out[found++] = r;
            }
        }
        return out;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(M, k) {
  const n = M[0].length, O = [], D = {}; A.step(`Search the ${k} rows whose ones end first.`, A.grid('mat', M)); for (let c = 0; c <= n && O.length < k; c++) { const F = []; M.forEach((q, r) => { if (O.length < k && (c === n || !q[c]) && (!c || q[c - 1])) { O.push(r); F.push(r); } }); F.forEach(r => (D[`${r},${Math.min(c, n - 1)}`] = 'ok')); A.step(`${c === n ? 'Rows without a 0' : `Column ${c}`}: ${F.length ? `row${F.length > 1 ? 's' : ''} ${F.join(' and ')}` : 'no row ends here'}.`, A.grid('mat', M, { hl: { ...(c < n ? Object.fromEntries(M.map((_, r) => [`${r},${c}`, 'sel'])) : {}), ...D } }), A.arr('weakest', O, { noIdx: true })); } A.step('Done.', A.arr('Result', O));
}
A.scenario('Three of five', '5 × 5 matrix, k = 3', () => run([[1, 1, 0, 0, 0], [1, 1, 1, 1, 0], [1, 0, 0, 0, 0], [1, 1, 0, 0, 0], [1, 1, 1, 1, 1]], 3));
A.scenario('Row without zeros', '2 × 2 matrix, k = 2', () => run([[1, 1], [0, 0]], 2));
""",
        ),
    ],
)
