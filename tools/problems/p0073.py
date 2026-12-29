"""73. Set Matrix Zeroes"""

PROBLEM = dict(
    num=73,
    slug='set-matrix-zeroes',
    title='Set Matrix Zeroes',
    diff='Medium',
    topic='Matrix',
    spec=r"""
Given an `m × n` integer matrix, if a cell is `0`, set its entire row and column to `0`. Do it **in place**.

**Example 1**
```
Input:  [[1,1,1],[1,0,1],[1,1,1]]
Output: [[1,0,1],[0,0,0],[1,0,1]]
```

**Example 2**
```
Input:  [[0,1,2,0],[3,4,5,2],[1,3,1,5]]
Output: [[0,0,0,0],[0,4,5,0],[0,3,1,0]]
```

**Constraints**
* `1 <= m, n <= 200`, `-2^31 <= matrix[i][j] <= 2^31 - 1`

**Follow-up:** a constant-space solution.
""",
    test=r"""
static SetMatrixZeroes solution;

TEST(centreZero) {
    std::vector<std::vector<int>> m = {{1, 1, 1}, {1, 0, 1}, {1, 1, 1}};
    solution.setZeroes(m);
    expectEqual({{1, 0, 1}, {0, 0, 0}, {1, 0, 1}}, m);
}

TEST(zerosInFirstRow) {
    std::vector<std::vector<int>> m = {{0, 1, 2, 0}, {3, 4, 5, 2}, {1, 3, 1, 5}};
    solution.setZeroes(m);
    expectEqual({{0, 0, 0, 0}, {0, 4, 5, 0}, {0, 3, 1, 0}}, m);
}

TEST(zeroInFirstColumnOnly) {
    std::vector<std::vector<int>> m = {{1, 2}, {0, 3}};
    solution.setZeroes(m);
    expectEqual({{0, 2}, {0, 0}}, m);
}
""",
    versions=[
        dict(
            name='Row and column sets',
            idea='Record which rows and columns contain a zero, then zero them in a second pass.',
            approach=r"""
**Two boolean arrays.** `zeroRow[i]` and `zeroCol[j]` are set for every zero. A second pass zeroes a cell if its row or column is flagged.

* Time: **O(m·n)** — two passes.
* Space: **O(m + n)** — the two flag arrays.
""",
            code=r"""
class SetMatrixZeroes {
public:
    void setZeroes(std::vector<std::vector<int>>& matrix) {
        int m = std::ssize(matrix), n = std::ssize(matrix[0]);
        std::vector<bool> zeroRow(m);
        std::vector<bool> zeroCol(n);
        for (int i = 0; i < m; ++i) {
            for (int j = 0; j < n; ++j) {
                if (matrix[i][j] == 0) {
                    zeroRow[i] = true;
                    zeroCol[j] = true;
                }
            }
        }
        for (int i = 0; i < m; ++i) {
            for (int j = 0; j < n; ++j) {
                if (zeroRow[i] || zeroCol[j]) matrix[i][j] = 0;
            }
        }
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(m) {
  const R = m.length, C = m[0].length, zr = new Array(R).fill(false), zc = new Array(C).fill(false);
  for (let i = 0; i < R; i++) for (let j = 0; j < C; j++) if (m[i][j] === 0) { zr[i] = zc[j] = true; A.step(`Zero at (${i},${j}): flag row ${i} and column ${j}.`, A.grid('matrix', m, { hl: { [`${i},${j}`]: 'bad' } }), A.arr('zeroRow', zr.map(Number)), A.arr('zeroCol', zc.map(Number))); }
  const z = [];
  for (let i = 0; i < R; i++) for (let j = 0; j < C; j++) if (zr[i] || zc[j]) { m[i][j] = 0; z.push([`${i},${j}`, 'bad']); }
  A.step('Second pass: zero every cell in a flagged row or column. The flags take O(m + n) space.', A.grid('matrix', m, { hl: z }), A.arr('zeroRow', zr.map(Number)), A.arr('zeroCol', zc.map(Number)));
}
A.scenario('Centre zero', 'matrix = [[1,1,1],[1,0,1],[1,1,1]]', () => run([[1, 1, 1], [1, 0, 1], [1, 1, 1]]));
""",
        ),
        dict(
            name='Markers in row/column 0',
            idea='Use the first row and first column as the zero markers, with two flags for the first row and column themselves.',
            approach=r"""
**Reuse the first row and column.** First remember whether row 0 and column 0 contain a zero. Then, for every zero at `(i, j)`
with `i, j >= 1`, mark `matrix[i][0] = 0` and `matrix[0][j] = 0`. Zero every inner cell whose row or column is marked. Finally
zero row 0 and column 0 if their flags are set.

* Time: **O(m·n)** — a few passes over the matrix.
* Space: **O(1)** — two boolean flags.
""",
            code=r"""
class SetMatrixZeroes {
public:
    void setZeroes(std::vector<std::vector<int>>& matrix) {
        int m = std::ssize(matrix), n = std::ssize(matrix[0]);
        bool firstRow = false, firstCol = false;
        for (int j = 0; j < n; ++j)
            if (matrix[0][j] == 0) firstRow = true;
        for (int i = 0; i < m; ++i)
            if (matrix[i][0] == 0) firstCol = true;
        for (int i = 1; i < m; ++i) {
            for (int j = 1; j < n; ++j) {
                if (matrix[i][j] == 0) {
                    matrix[i][0] = 0;
                    matrix[0][j] = 0;
                }
            }
        }
        for (int i = 1; i < m; ++i) {
            for (int j = 1; j < n; ++j) {
                if (matrix[i][0] == 0 || matrix[0][j] == 0) matrix[i][j] = 0;
            }
        }
        if (firstRow) std::fill(matrix[0].begin(), matrix[0].end(), 0);
        if (firstCol)
            for (int i = 0; i < m; ++i) matrix[i][0] = 0;
    }
};
""",
            trace=r"""
function run(m) {
  const R = m.length, C = m[0].length;
  const fr = m[0].includes(0), fc = m.some(r => r[0] === 0);
  const marks = () => [...Array(C).keys()].map(j => [`0,${j}`, 'alt']).concat([...Array(R).keys()].map(i => [`${i},0`, 'alt']));
  A.step(`Row 0 and column 0 (purple) will store the markers. First note whether they hold a zero themselves: row 0 ${fr ? 'does' : 'does not'}, column 0 ${fc ? 'does' : 'does not'}.`, A.grid('matrix', m, { hl: marks() }), A.vars({ firstRowHasZero: fr, firstColHasZero: fc }));
  for (let i = 1; i < R; i++) for (let j = 1; j < C; j++) if (m[i][j] === 0) {
    m[i][0] = 0; m[0][j] = 0;
    A.step(`Zero at (${i},${j}): mark row ${i} in column 0 and column ${j} in row 0.`, A.grid('matrix', m, { hl: marks().concat([[`${i},${j}`, 'bad'], [`${i},0`, 'cur'], [`0,${j}`, 'cur']]) }));
  }
  const z = [];
  for (let i = 1; i < R; i++) for (let j = 1; j < C; j++) if ((m[i][0] === 0 || m[0][j] === 0) && m[i][j] !== 0) { m[i][j] = 0; z.push([`${i},${j}`, 'bad']); }
  A.step('Zero every inner cell whose row or column is marked.', A.grid('matrix', m, { hl: marks().concat(z) }));
  if (fr) { m[0].fill(0); A.step('Row 0 had a zero originally, so zero all of row 0.', A.grid('matrix', m, { hl: m[0].map((_, j) => [`0,${j}`, 'bad']) })); }
  if (fc) { m.forEach(r => (r[0] = 0)); A.step('Column 0 had a zero originally, so zero all of column 0.', A.grid('matrix', m, { hl: m.map((_, i) => [`${i},0`, 'bad']) })); }
  A.step('Done, using only two extra flags.', A.grid('matrix', m), A.text('Result', JSON.stringify(m), 'ok'));
}
A.scenario('Centre zero', 'matrix = [[1,1,1],[1,0,1],[1,1,1]]', () => run([[1, 1, 1], [1, 0, 1], [1, 1, 1]]));
A.scenario('Zeros in row 0', 'matrix = [[0,1,2,0],[3,4,5,2],[1,3,1,5]]', () => run([[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]]));
""",
        ),
    ],
)
