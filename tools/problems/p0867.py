"""867. Transpose Matrix"""

PROBLEM = dict(
    num=867,
    slug='transpose-matrix',
    title='Transpose Matrix',
    diff='Easy',
    topic='Matrix',
    spec=r"""
Return the transpose of `matrix`: rows become columns.

**Example**
```
[[1,2,3],[4,5,6]] → [[1,4],[2,5],[3,6]]
```

**Constraints**
* `1 <= m * n <= 10^5`
""",
    test=r"""
static TransposeMatrix solution;

TEST(examples) {
    expectEqual({{1, 4, 7}, {2, 5, 8}, {3, 6, 9}}, solution.transpose({{1, 2, 3}, {4, 5, 6}, {7, 8, 9}}));
    expectEqual({{1, 4}, {2, 5}, {3, 6}}, solution.transpose({{1, 2, 3}, {4, 5, 6}}));
    expectEqual({{7}}, solution.transpose({{7}}));
}
""",
    versions=[
        dict(
            name='Block by block',
            idea='Copy small squares so that both matrices stay in the processor cache.',
            approach=r"""
**Same work, better order.** Writing column by column jumps through the memory of a large result. Working in blocks of 32 × 32 touches only a few rows at a time, which is faster for big matrices.

* Time: **O(m · n)** — each element once.
* Space: **O(1)** — besides the result.
""",
            code=r"""
class TransposeMatrix {
public:
    std::vector<std::vector<int>> transpose(const std::vector<std::vector<int>>& matrix) {
        int m = std::ssize(matrix), n = std::ssize(matrix[0]), block = 32;
        std::vector<std::vector<int>> out(n, std::vector<int>(m));
        for (int top = 0; top < m; top += block)
            for (int left = 0; left < n; left += block)
                for (int r = top; r < std::min(m, top + block); ++r)
                    for (int c = left; c < std::min(n, left + block); ++c) out[c][r] = matrix[r][c];
        return out;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(M, b) {
  const m = M.length, n = M[0].length, o = [...Array(n)].map(() => new Array(m).fill('')); A.step(`Copy blocks of ${b} × ${b} (32 × 32 in the program).`, A.grid('matrix', M), A.grid('result', o)); for (let t = 0; t < m; t += b) for (let l = 0; l < n; l += b) { const h = {}, g = {}; for (let r = t; r < Math.min(m, t + b); r++) for (let c = l; c < Math.min(n, l + b); c++) { o[c][r] = M[r][c]; h[`${r},${c}`] = 'cur'; g[`${c},${r}`] = 'ok'; } A.step(`Block at (${t}, ${l}) goes to (${l}, ${t}).`, A.grid('matrix', M, { hl: h }), A.grid('result', o, { hl: g })); } A.step('Rows have become columns.', A.grid('Result', o));
}
A.scenario('Six blocks', '4 × 6', () => run([[1, 2, 3, 4, 5, 6], [7, 8, 9, 10, 11, 12], [13, 14, 15, 16, 17, 18], [19, 20, 21, 22, 23, 24]], 2));
""",
        ),
        dict(
            name='Swap row and column',
            idea='The element at row r and column c moves to row c and column r.',
            approach=r"""
**New matrix.** The result has `n` rows and `m` columns. Copy each element to its mirrored place.

* Time: **O(m · n)** — each element once.
* Space: **O(1)** — besides the result.
""",
            code=r"""
class TransposeMatrix {
public:
    std::vector<std::vector<int>> transpose(const std::vector<std::vector<int>>& matrix) {
        int m = std::ssize(matrix), n = std::ssize(matrix[0]);
        std::vector<std::vector<int>> out(n, std::vector<int>(m));
        for (int r = 0; r < m; ++r)
            for (int c = 0; c < n; ++c) out[c][r] = matrix[r][c];
        return out;
    }
};
""",
            trace=r"""
function run(M) {
  const m = M.length, n = M[0].length, o = [...Array(n)].map(() => new Array(m).fill('')); A.step(`${m} × ${n} becomes ${n} × ${m}.`, A.grid('matrix', M), A.grid('result', o)); M.forEach((r, i) => r.forEach((x, j) => { o[j][i] = x; A.step(`${x}: from (${i}, ${j}) to (${j}, ${i}).`, A.grid('matrix', M, { hl: { [`${i},${j}`]: 'cur' } }), A.grid('result', o, { hl: { [`${j},${i}`]: 'ok' } })); })); A.step('Rows have become columns.', A.grid('Result', o));
}
A.scenario('Two rows', '2 × 3', () => run([[1, 2, 3], [4, 5, 6]]));
A.scenario('Square', '3 × 3', () => run([[1, 2, 3], [4, 5, 6], [7, 8, 9]]));
""",
        ),
    ],
)
