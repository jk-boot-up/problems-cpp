"""48. Rotate Image"""

PROBLEM = dict(
    num=48,
    slug='rotate-image',
    title='Rotate Image',
    diff='Medium',
    topic='Matrix',
    spec=r"""
Rotate an `n × n` matrix by 90 degrees **clockwise**, **in place** (do not allocate another matrix).

**Example 1**
```
Input:  [[1,2,3],[4,5,6],[7,8,9]]
Output: [[7,4,1],[8,5,2],[9,6,3]]
```

**Example 2**
```
Input:  [[5,1,9,11],[2,4,8,10],[13,3,6,7],[15,14,12,16]]
Output: [[15,13,2,5],[14,3,4,1],[12,6,8,9],[16,7,10,11]]
```

**Constraints**
* `1 <= n <= 20`, `-1000 <= matrix[i][j] <= 1000`
""",
    test=r"""
static RotateImage solution;

TEST(threeByThree) {
    std::vector<std::vector<int>> m = {{1, 2, 3}, {4, 5, 6}, {7, 8, 9}};
    solution.rotate(m);
    expectEqual({{7, 4, 1}, {8, 5, 2}, {9, 6, 3}}, m);
}

TEST(fourByFour) {
    std::vector<std::vector<int>> m = {{5, 1, 9, 11}, {2, 4, 8, 10}, {13, 3, 6, 7}, {15, 14, 12, 16}};
    solution.rotate(m);
    expectEqual({{15, 13, 2, 5}, {14, 3, 4, 1}, {12, 6, 8, 9}, {16, 7, 10, 11}}, m);
}

TEST(single) {
    std::vector<std::vector<int>> m = {{1}};
    solution.rotate(m);
    expectEqual({{1}}, m);
}
""",
    versions=[
        dict(
            name='Copy into a new matrix',
            idea='Cell (i, j) moves to (j, n−1−i); fill a copy, then copy it back.',
            approach=r"""
**Extra matrix.** Write `rotated[j][n-1-i] = matrix[i][j]` for every cell, then copy `rotated` back row by row.
Easy to reason about, but it breaks the in-place requirement.

* Time: **O(n²)** — each cell is copied twice.
* Space: **O(n²)** — the second matrix.
""",
            code=r"""
class RotateImage {
public:
    void rotate(std::vector<std::vector<int>>& matrix) {
        int n = std::ssize(matrix);
        std::vector<std::vector<int>> rotated(n, std::vector<int>(n));
        for (int i = 0; i < n; ++i) {
            for (int j = 0; j < n; ++j) {
                rotated[j][n - 1 - i] = matrix[i][j];
            }
        }
        for (int i = 0; i < n; ++i) {
            matrix[i] = rotated[i];
        }
    }
};
""",
            tc='n2',
            sc='n2',
            trace=r"""
function run(m) {
  const n = m.length, out = Array.from({ length: n }, () => new Array(n).fill(''));
  A.step('Cell (i, j) moves to (j, n − 1 − i). Fill a new matrix.', A.grid('matrix', m), A.grid('rotated', out));
  for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) { out[j][n - 1 - i] = m[i][j]; A.step(`(${i},${j}) = ${m[i][j]} goes to (${j},${n - 1 - i}).`, A.grid('matrix', m, { hl: { [`${i},${j}`]: 'cur' } }), A.grid('rotated', out, { hl: { [`${j},${n - 1 - i}`]: 'ok' } })); }
  A.step('Copy it back. This needs a second n × n matrix.', A.grid('matrix', out, { hl: out.flatMap((r, i) => r.map((_, j) => [`${i},${j}`, 'ok'])) }));
}
A.scenario('3 × 3', 'matrix = [[1,2,3],[4,5,6],[7,8,9]]', () => run([[1, 2, 3], [4, 5, 6], [7, 8, 9]]));
""",
        ),
        dict(
            name='Transpose + reverse rows',
            idea='A clockwise rotation equals a transpose followed by reversing every row.',
            approach=r"""
**Transpose, then mirror.** Swap `a[i][j]` with `a[j][i]` for `j > i` (transpose), then reverse each row.
Element `(i, j)` ends at `(j, n-1-i)`, which is exactly the clockwise rotation.

* Time: **O(n²)** — every cell is swapped a constant number of times.
* Space: **O(1)** — swaps in place.
""",
            code=r"""
class RotateImage {
public:
    void rotate(std::vector<std::vector<int>>& matrix) {
        int n = std::ssize(matrix);
        for (int i = 0; i < n; ++i) {
            for (int j = i + 1; j < n; ++j) {
                std::swap(matrix[i][j], matrix[j][i]);
            }
        }
        for (std::vector<int>& row : matrix) {
            for (int l = 0, r = n - 1; l < r; ++l, --r) {
                std::swap(row[l], row[r]);
            }
        }
    }
};
""",
            trace=r"""
function run(m) {
  const n = m.length;
  A.step('Step 1: transpose. Swap each cell above the diagonal with its mirror below it.', A.grid('matrix', m, { hl: m.flatMap((r, i) => r.map((_, j) => [`${i},${j}`, i === j ? 'alt' : ''])) }));
  for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) {
    [m[i][j], m[j][i]] = [m[j][i], m[i][j]];
    A.step(`Swap (${i},${j}) with (${j},${i}).`, A.grid('matrix', m, { hl: { [`${i},${j}`]: 'cur', [`${j},${i}`]: 'cur' } }));
  }
  A.step('The matrix is transposed: rows have become columns. Step 2: reverse every row.', A.grid('matrix', m));
  m.forEach((row, i) => { row.reverse(); A.step(`Reverse row ${i}.`, A.grid('matrix', m, { hl: row.map((_, j) => [`${i},${j}`, 'ok']) })); });
  A.step('The matrix is rotated 90° clockwise, using no extra matrix.', A.grid('matrix', m, { hl: m.flatMap((r, i) => r.map((_, j) => [`${i},${j}`, 'ok'])) }));
}
A.scenario('3 × 3', 'matrix = [[1,2,3],[4,5,6],[7,8,9]]', () => run([[1, 2, 3], [4, 5, 6], [7, 8, 9]]));
A.scenario('4 × 4', 'the second example', () => run([[5, 1, 9, 11], [2, 4, 8, 10], [13, 3, 6, 7], [15, 14, 12, 16]]));
""",
        ),
    ],
)
