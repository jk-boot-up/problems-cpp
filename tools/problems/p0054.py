"""54. Spiral Matrix"""

PROBLEM = dict(
    num=54,
    slug='spiral-matrix',
    title='Spiral Matrix',
    diff='Medium',
    topic='Matrix',
    spec=r"""
Given an `m × n` matrix, return all of its elements in **spiral order** (clockwise, starting at the top-left).

**Example 1**
```
Input:  [[1,2,3],[4,5,6],[7,8,9]]
Output: [1,2,3,6,9,8,7,4,5]
```

**Example 2**
```
Input:  [[1,2,3,4],[5,6,7,8],[9,10,11,12]]
Output: [1,2,3,4,8,12,11,10,9,5,6,7]
```

**Constraints**
* `1 <= m, n <= 10`, `-100 <= matrix[i][j] <= 100`
""",
    test=r"""
static SpiralMatrix solution;

TEST(square) { expectEqual({1, 2, 3, 6, 9, 8, 7, 4, 5}, solution.spiralOrder({{1, 2, 3}, {4, 5, 6}, {7, 8, 9}})); }

TEST(wide) {
    expectEqual({1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7},
                solution.spiralOrder({{1, 2, 3, 4}, {5, 6, 7, 8}, {9, 10, 11, 12}}));
}

TEST(singleColumn) { expectEqual({1, 2, 3}, solution.spiralOrder({{1}, {2}, {3}})); }
""",
    versions=[
        dict(
            name='Walk and turn at obstacles',
            idea='Go straight on until the border or a visited cell, then turn right.',
            approach=r"""
**Simulation with marks.** The direction `(dr, dc)` becomes `(dc, -dr)` after a right turn. Before each step, look at the next cell; if it is outside or already visited, turn first.

* Time: **O(m · n)** — one step per cell.
* Space: **O(m · n)** — the marks.
""",
            code=r"""
class SpiralMatrix {
public:
    std::vector<int> spiralOrder(const std::vector<std::vector<int>>& matrix) {
        int m = std::ssize(matrix), n = std::ssize(matrix[0]), r = 0, c = 0, dr = 0, dc = 1;
        std::vector<std::vector<bool>> seen(m, std::vector<bool>(n));
        std::vector<int> out;
        for (int i = 0; i < m * n; ++i) {
            out.push_back(matrix[r][c]);
            seen[r][c] = true;
            int a = r + dr, b = c + dc;
            if (a < 0 || b < 0 || a == m || b == n || seen[a][b]) {
                int t = dr;
                dr = dc;
                dc = -t;
            }
            r += dr;
            c += dc;
        }
        return out;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(M) {
  const m = M.length, n = M[0].length, S = {}, O = []; let r = 0, c = 0, d = [0, 1]; A.step('Begin in the upper left corner and go right.', A.grid('matrix', M)); for (let i = 0; i < m * n; i++) { O.push(M[r][c]); S[`${r},${c}`] = 'ok'; const a = r + d[0], b = c + d[1], t = M[a]?.[b] === undefined || S[`${a},${b}`]; A.step(`Visit ${M[r][c]}.${t && i < m * n - 1 ? ` The next cell is ${M[a]?.[b] === undefined ? 'outside' : 'visited'}: turn right.` : ''}`, A.grid('matrix', M, { hl: { ...S, [`${r},${c}`]: 'cur' } }), A.arr('out', O, { noIdx: true })); if (t) d = [d[1], -d[0]]; r += d[0]; c += d[1]; } A.step('All cells are visited.', A.arr('Result', O, { noIdx: true }));
}
A.scenario('Square', '3 × 3', () => run([[1, 2, 3], [4, 5, 6], [7, 8, 9]]));
A.scenario('Wide matrix', '3 × 4', () => run([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]));
""",
        ),
        dict(
            name='Shrinking boundaries',
            idea='Peel the matrix layer by layer: walk the top row, right column, bottom row and left column, shrinking the bounds.',
            approach=r"""
**Four boundaries.** Keep `top`, `bottom`, `left`, `right`. Walk the top row left→right (`top++`), the right column top→bottom
(`right--`), then, if rows remain, the bottom row right→left (`bottom--`), and if columns remain, the left column bottom→top
(`left++`). Repeat until the bounds cross.

* Time: **O(m·n)** — every cell is visited once.
* Space: **O(1)** — four bounds, apart from the output list.
""",
            code=r"""
class SpiralMatrix {
public:
    std::vector<int> spiralOrder(const std::vector<std::vector<int>>& matrix) {
        std::vector<int> out;
        int top = 0, bottom = std::ssize(matrix) - 1, left = 0, right = std::ssize(matrix[0]) - 1;
        while (top <= bottom && left <= right) {
            for (int c = left; c <= right; ++c) out.push_back(matrix[top][c]);
            ++top;
            for (int r = top; r <= bottom; ++r) out.push_back(matrix[r][right]);
            --right;
            if (top <= bottom) {
                for (int c = right; c >= left; --c) out.push_back(matrix[bottom][c]);
                --bottom;
            }
            if (left <= right) {
                for (int r = bottom; r >= top; --r) out.push_back(matrix[r][left]);
                ++left;
            }
        }
        return out;
    }
};
""",
            trace=r"""
function run(m) {
  let top = 0, bottom = m.length - 1, left = 0, right = m[0].length - 1;
  const out = [], seen = [];
  const visit = (r, c, dir) => { out.push(m[r][c]); seen.push([`${r},${c}`, 'ok']); A.step(`Walk ${dir}: take ${m[r][c]}.`, A.grid('matrix', m, { hl: seen.slice(0, -1).concat([[`${r},${c}`, 'cur']]) }), A.arr('output', out, { hl: { [out.length - 1]: 'ok' } }), A.vars({ top, bottom, left, right })); };
  A.step('Walk around the outer layer clockwise, then shrink the bounds and repeat.', A.grid('matrix', m), A.vars({ top, bottom, left, right }));
  while (top <= bottom && left <= right) {
    for (let c = left; c <= right; c++) visit(top, c, 'right along the top row');
    top++;
    for (let r = top; r <= bottom; r++) visit(r, right, 'down the right column');
    right--;
    if (top <= bottom) { for (let c = right; c >= left; c--) visit(bottom, c, 'left along the bottom row'); bottom--; }
    if (left <= right) { for (let r = bottom; r >= top; r--) visit(r, left, 'up the left column'); left++; }
  }
  A.step('The bounds crossed, so every cell has been visited.', A.grid('matrix', m, { hl: seen }), A.text('Result', JSON.stringify(out), 'ok'));
}
A.scenario('3 × 3', 'matrix = [[1,2,3],[4,5,6],[7,8,9]]', () => run([[1, 2, 3], [4, 5, 6], [7, 8, 9]]));
A.scenario('3 × 4', 'matrix = [[1..4],[5..8],[9..12]]', () => run([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]));
""",
        ),
    ],
)
