"""498. Diagonal Traverse"""

PROBLEM = dict(
    num=498,
    slug='diagonal-traverse',
    title='Diagonal Traverse',
    diff='Medium',
    topic='Matrix',
    spec=r"""
Return all elements of an `m x n` matrix in diagonal order: start at the top-left, go up-right along the first diagonal, down-left along the next, and so on.

**Example**
```
[[1,2,3],[4,5,6],[7,8,9]] → [1,2,4,7,5,3,6,8,9]
[[1,2],[3,4]]             → [1,2,3,4]
```

**Constraints**
* `1 <= m * n <= 10^4`
""",
    test=r"""
static DiagonalTraverse solution;

TEST(examples) {
    expectEqual({1, 2, 4, 7, 5, 3, 6, 8, 9}, solution.findDiagonalOrder({{1, 2, 3}, {4, 5, 6}, {7, 8, 9}}));
    expectEqual({1, 2, 3, 4}, solution.findDiagonalOrder({{1, 2}, {3, 4}}));
    expectEqual({1, 2, 3}, solution.findDiagonalOrder({{1, 2, 3}}));
    expectEqual({1, 2, 3}, solution.findDiagonalOrder({{1}, {2}, {3}}));
}
""",
    versions=[
        dict(
            name='Group cells by r + c',
            idea='Read the matrix row by row into one list per diagonal, then reverse every second list.',
            approach=r"""
**Buckets.** Row by row reading fills each bucket from top to bottom. That is right for the downward diagonals; the even ones are reversed.

* Time: **O(m · n)** — each cell twice.
* Space: **O(m · n)** — the buckets.
""",
            code=r"""
class DiagonalTraverse {
public:
    std::vector<int> findDiagonalOrder(const std::vector<std::vector<int>>& mat) {
        int m = std::ssize(mat), n = std::ssize(mat[0]);
        std::vector<std::vector<int>> diagonals(m + n - 1);
        for (int r = 0; r < m; ++r) {
            for (int c = 0; c < n; ++c) diagonals[r + c].push_back(mat[r][c]);
        }
        std::vector<int> out;
        for (int d = 0; d < std::ssize(diagonals); ++d) {
            const std::vector<int>& diagonal = diagonals[d];
            if (d % 2 == 0) out.insert(out.end(), diagonal.rbegin(), diagonal.rend());
            else out.insert(out.end(), diagonal.begin(), diagonal.end());
        }
        return out;
    }
};
""",
            tc='n2',
            sc='n2',
            trace=r"""
function run(g) {
  const b = Array.from({ length: g.length + g[0].length - 1 }, () => []); const V = () => A.map('diagonal → cells', Object.fromEntries(b.map((x, i) => [i, x.slice()]))); A.step('One bucket per diagonal.', A.grid('mat', g), V());
  g.forEach((row, r) => { row.forEach((x, c) => b[r + c].push(x)); A.step(`Row ${r}: put each cell in bucket row + column.`, A.grid('mat', g, { hl: Object.fromEntries(row.map((_, c) => [`${r},${c}`, 'cur'])) }), V()); });
  b.forEach((x, i) => i % 2 || x.reverse()); A.step('Reverse the even buckets, which are read upwards.', V()); A.step('Join them.', A.arr('Result', b.flat()));
}
A.scenario('Square matrix', '3 × 3', () => run([[1, 2, 3], [4, 5, 6], [7, 8, 9]]));
""",
        ),
        dict(
            name='Walk diagonal by diagonal',
            idea='All cells of a diagonal share r + c; even diagonals go up, odd ones go down.',
            approach=r"""
**Compute each diagonal's start.** On diagonal `d = r + c`, going up starts at the lowest possible row `min(d, m - 1)`; going down starts at the highest possible row `max(0, d - n + 1)`. Walk until the border is crossed.

* Time: **O(m · n)** — each cell once.
* Space: **O(1)** — besides the output.
""",
            code=r"""
class DiagonalTraverse {
public:
    std::vector<int> findDiagonalOrder(const std::vector<std::vector<int>>& mat) {
        int m = std::ssize(mat), n = std::ssize(mat[0]), k = 0;
        std::vector<int> out(m * n);
        for (int d = 0; d < m + n - 1; ++d) {
            bool up = d % 2 == 0;
            int r = up ? std::min(d, m - 1) : std::max(0, d - n + 1);
            for (int c = d - r; r >= 0 && c >= 0 && r < m && c < n; r += up ? -1 : 1, c = d - r) out[k++] = mat[r][c];
        }
        return out;
    }
};
""",
            trace=r"""
function run(g) {
  const m = g.length, n = g[0].length, out = []; A.step('Cells with the same row + column form a diagonal.', A.grid('mat', g));
  for (let d = 0; d < m + n - 1; d++) { const up = d % 2 === 0, hl = {}, got = []; for (let r = up ? Math.min(d, m - 1) : Math.max(0, d - n + 1); r >= 0 && r < m && d - r >= 0 && d - r < n; r += up ? -1 : 1) { hl[`${r},${d - r}`] = up ? 'cur' : 'alt'; got.push(g[r][d - r]); } out.push(...got); A.step(`Diagonal ${d} goes ${up ? 'up' : 'down'}: ${got.join(', ')}.`, A.grid('mat', g, { hl }), A.arr('output', out)); }
  A.step('Every cell has been read once.', A.arr('Result', out));
}
A.scenario('Square matrix', '3 × 3', () => run([[1, 2, 3], [4, 5, 6], [7, 8, 9]]));
A.scenario('Wide matrix', '2 × 4', () => run([[1, 2, 3, 4], [5, 6, 7, 8]]));
""",
        ),
    ],
)
