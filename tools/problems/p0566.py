"""566. Reshape the Matrix"""

PROBLEM = dict(
    num=566,
    slug='reshape-the-matrix',
    title='Reshape the Matrix',
    diff='Easy',
    topic='Matrix',
    spec=r"""
Reshape an `m × n` matrix into `r × c`, filling row by row in the original row-major order. If `r × c != m × n`, return the original matrix.

**Example**
```
mat = [[1,2],[3,4]], r = 1, c = 4 → [[1,2,3,4]]
mat = [[1,2],[3,4]], r = 2, c = 4 → [[1,2],[3,4]]
```

**Constraints**
* `1 <= m, n <= 100`
""",
    test=r"""
static ReshapeMatrix solution;

TEST(examples) {
    expectEqual({{1, 2, 3, 4}}, solution.matrixReshape({{1, 2}, {3, 4}}, 1, 4));
    expectEqual({{1, 2}, {3, 4}}, solution.matrixReshape({{1, 2}, {3, 4}}, 2, 4));
    expectEqual({{1}, {2}, {3}, {4}}, solution.matrixReshape({{1, 2}, {3, 4}}, 4, 1));
}
""",
    versions=[
        dict(
            name='Put everything into one row',
            idea='Write the matrix into a flat array and cut it into new rows.',
            approach=r"""
**Two steps.** The flat array has the reading order of the old matrix. Each new row is a part of length `c`. The index formula of the next version makes the array unnecessary.

* Time: **O(m · n)** — each number is copied twice.
* Space: **O(m · n)** — flat array and result.
""",
            code=r"""
class ReshapeMatrix {
public:
    std::vector<std::vector<int>> matrixReshape(const std::vector<std::vector<int>>& mat, int r, int c) {
        int n = std::ssize(mat[0]);
        if (std::ssize(mat) * n != r * c) return mat;
        std::vector<int> flat(r * c);
        for (int i = 0; i < std::ssize(mat); ++i) std::copy_n(mat[i].begin(), n, flat.begin() + i * n);
        std::vector<std::vector<int>> out(r);
        for (int i = 0; i < r; ++i) out[i] = std::vector<int>(flat.begin() + i * c, flat.begin() + ((i + 1) * c));
        return out;
    }
};
""",
            tc='n2',
            sc='n2',
            trace=r"""
function run(M, r, c) {
  const F = M.flat(), n = M[0].length; A.step(`Change ${M.length} × ${n} to ${r} × ${c}.`, A.grid('mat', M)); if (F.length !== r * c) { A.step(`${F.length} numbers do not fit into ${r * c} places: return the old matrix.`, A.grid('Result', M)); return; } M.forEach((q, i) => A.step(`Copy row ${i}.`, A.grid('mat', M, { hl: Object.fromEntries(q.map((_, j) => [`${i},${j}`, 'cur'])) }), A.arr('flat', F.map((x, k) => (k < (i + 1) * n ? x : '')), { range: [i * n, (i + 1) * n - 1] }))); const O = Array.from({ length: r }, () => Array(c).fill('')); for (let i = 0; i < r; i++) { for (let j = 0; j < c; j++) O[i][j] = F[i * c + j]; A.step(`The places ${i * c} to ${(i + 1) * c - 1} become row ${i}.`, A.arr('flat', F, { range: [i * c, (i + 1) * c - 1] }), A.grid('out', O, { hl: Object.fromEntries(O[i].map((_, j) => [`${i},${j}`, 'ok'])) })); }
}
A.scenario('Possible', '2 × 3 to 3 × 2', () => run([[1, 2, 3], [4, 5, 6]], 3, 2));
A.scenario('One row', '2 × 2 to 1 × 4', () => run([[1, 2], [3, 4]], 1, 4));
""",
        ),
        dict(
            name='Row-major index mapping',
            idea='Read cells in row-major order and write them in the same order into an r × c matrix.',
            approach=r"""
**Flat index.** Cell number `k` lives at `(k / n, k % n)` in the input and at `(k / c, k % c)` in the output.

* Time: **O(m·n)** — each cell once.
* Space: **O(m·n)** — the new matrix.
""",
            code=r"""
class ReshapeMatrix {
public:
    std::vector<std::vector<int>> matrixReshape(const std::vector<std::vector<int>>& mat, int r, int c) {
        int m = std::ssize(mat), n = std::ssize(mat[0]);
        if (m * n != r * c) return mat;
        std::vector<std::vector<int>> out(r, std::vector<int>(c));
        for (int k = 0; k < m * n; ++k) out[k / c][k % c] = mat[k / n][k % n];
        return out;
    }
};
""",
            trace=r"""
function run(mat, r, c) {
  const m = mat.length, n = mat[0].length, out = [...Array(r)].map(() => new Array(c).fill(''));
  A.step(`Read the ${m} × ${n} matrix row by row and refill a ${r} × ${c} matrix in the same order.`, A.grid('input', mat), A.grid('output', out));
  for (let k = 0; k < m * n; k++) { out[Math.floor(k / c)][k % c] = mat[Math.floor(k / n)][k % n]; A.step(`Cell #${k} (${mat[Math.floor(k / n)][k % n]}) goes from (${Math.floor(k / n)},${k % n}) to (${Math.floor(k / c)},${k % c}).`, A.grid('input', mat, { hl: { [`${Math.floor(k / n)},${k % n}`]: 'cur' } }), A.grid('output', out, { hl: { [`${Math.floor(k / c)},${k % c}`]: 'ok' } })); }
}
A.scenario('2 × 3 → 3 × 2', 'mat = [[1,2,3],[4,5,6]]', () => run([[1, 2, 3], [4, 5, 6]], 3, 2));
""",
        ),
    ],
)
