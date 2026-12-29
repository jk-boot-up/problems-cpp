"""766. Toeplitz Matrix"""

PROBLEM = dict(
    num=766,
    slug='toeplitz-matrix',
    title='Toeplitz Matrix',
    diff='Easy',
    topic='Matrix',
    spec=r"""
A matrix is Toeplitz if all diagonals from the upper left to the lower right contain equal values. Return whether this is the case.

**Example**
```
[[1,2,3,4],[5,1,2,3],[9,5,1,2]] → true
[[1,2],[2,2]]                   → false
```

**Constraints**
* up to `20 × 20` values
""",
    test=r"""
static ToeplitzMatrix solution;

TEST(examples) {
    expectTrue(solution.isToeplitzMatrix({{1, 2, 3, 4}, {5, 1, 2, 3}, {9, 5, 1, 2}}));
    expectFalse(solution.isToeplitzMatrix({{1, 2}, {2, 2}}));
    expectTrue(solution.isToeplitzMatrix({{7}}));
}
""",
    versions=[
        dict(
            name='One value per diagonal',
            idea='Store the first value of each diagonal and compare all others with it.',
            approach=r"""
**Diagonal number.** All cells of a diagonal have the same `row - column`. With `n - 1` added, this is an index into an array.

* Time: **O(m · n)** — each cell once.
* Space: **O(m + n)** — one entry per diagonal.
""",
            code=r"""
class ToeplitzMatrix {
public:
    bool isToeplitzMatrix(const std::vector<std::vector<int>>& matrix) {
        int m = std::ssize(matrix), n = std::ssize(matrix[0]);
        std::vector<std::optional<int>> value(m + n - 1);
        for (int r = 0; r < m; ++r) {
            for (int c = 0; c < n; ++c) {
                int d = r - c + n - 1;
                if (!value[d].has_value()) value[d] = matrix[r][c];
                else if ((*value[d]) != matrix[r][c]) return false;
            }
        }
        return true;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(M) {
  const n = M[0].length, V = new Array(M.length + n - 1).fill(''); A.step('Diagonal number: row − column + width − 1.', A.grid('matrix', M), A.grid('diagonal', M.map((r, i) => r.map((_, j) => i - j + n - 1)))); for (let r = 0; r < M.length; r++) for (let c = 0; c < n; c++) { const d = r - c + n - 1, e = V[d] === '', o = e || V[d] === M[r][c]; if (e) V[d] = M[r][c]; A.step(`${M[r][c]} on diagonal ${d}: ${e ? 'first value' : o ? 'equal' : `different from ${V[d]}`}.`, A.grid('matrix', M, { hl: { [`${r},${c}`]: o ? 'ok' : 'bad' } }), A.arr('value of the diagonal', V, { hl: { [d]: o ? 'ok' : 'bad' } })); if (!o) { A.step('Not Toeplitz.', A.text('Result', false, 'bad')); return; } } A.step('Every diagonal has one value.', A.text('Result', true, 'ok'));
}
A.scenario('Toeplitz', '3 × 4', () => run([[1, 2, 3, 4], [5, 1, 2, 3], [9, 5, 1, 2]]));
A.scenario('Different values', '2 × 3', () => run([[1, 2, 3], [2, 1, 5]]));
""",
        ),
        dict(
            name='Compare with the upper left neighbour',
            idea='If every cell equals its upper left neighbour, each diagonal has one value.',
            approach=r"""
**Local test.** Equality passes along a diagonal from cell to cell, so comparing neighbours is enough. Row by row, only the previous row is needed, which also helps if the matrix does not fit into memory.

* Time: **O(m · n)** — one comparison per cell.
* Space: **O(1)**
""",
            code=r"""
class ToeplitzMatrix {
public:
    bool isToeplitzMatrix(const std::vector<std::vector<int>>& matrix) {
        for (int r = 1; r < std::ssize(matrix); ++r)
            for (int c = 1; c < std::ssize(matrix[0]); ++c)
                if (matrix[r][c] != matrix[r - 1][c - 1]) return false;
        return true;
    }
};
""",
            trace=r"""
function run(M) {
  A.step('Compare each cell with its upper left neighbour.', A.grid('matrix', M)); const D = {}; for (let r = 1; r < M.length; r++) for (let c = 1; c < M[0].length; c++) { const o = M[r][c] === M[r - 1][c - 1]; A.step(`${M[r][c]} in row ${r}, column ${c}; upper left ${M[r - 1][c - 1]}: ${o ? 'equal' : 'different'}.`, A.grid('matrix', M, { hl: { ...D, [`${r},${c}`]: o ? 'ok' : 'bad', [`${r - 1},${c - 1}`]: o ? 'ok' : 'bad' } })); D[`${r},${c}`] = 'sel'; if (!o) { A.step('This diagonal has different values.', A.grid('matrix', M)); A.step('Not Toeplitz.', A.text('Result', false, 'bad')); return; } } A.step('Every diagonal has one value.', A.text('Result', true, 'ok'));
}
A.scenario('Toeplitz', '3 × 4', () => run([[1, 2, 3, 4], [5, 1, 2, 3], [9, 5, 1, 2]]));
A.scenario('Different values', '2 × 3', () => run([[1, 2, 3], [2, 1, 5]]));
""",
        ),
    ],
)
