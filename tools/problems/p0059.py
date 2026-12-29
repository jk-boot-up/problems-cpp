"""59. Spiral Matrix II"""

PROBLEM = dict(
    num=59,
    slug='spiral-matrix-ii',
    title='Spiral Matrix II',
    diff='Medium',
    topic='Matrix',
    spec=r"""
Generate an `n × n` matrix filled with `1 .. n²` in clockwise spiral order.

**Example**
```
n = 3 → [[1,2,3],[8,9,4],[7,6,5]]
```

**Constraints**
* `1 <= n <= 20`
""",
    test=r"""
static SpiralMatrixII solution;

TEST(examples) {
    expectEqual({{1, 2, 3}, {8, 9, 4}, {7, 6, 5}}, solution.generateMatrix(3));
    expectEqual({{1}}, solution.generateMatrix(1));
    expectEqual({{1, 2, 3, 4}, {12, 13, 14, 5}, {11, 16, 15, 6}, {10, 9, 8, 7}}, solution.generateMatrix(4));
}
""",
    versions=[
        dict(
            name='Turn at obstacles',
            idea='Walk straight on and turn right if the next cell is taken.',
            approach=r"""
**Simulation.** Four directions stand in order. Before each step, look at the next cell; if it is outside or not 0 any more, take the next direction. The matrix itself shows which cells are taken.

* Time: **O(n²)** — one step per cell.
* Space: **O(1)** — besides the result.
""",
            code=r"""
class SpiralMatrixII {
public:
    std::vector<std::vector<int>> generateMatrix(int n) {
        std::vector<std::vector<int>> matrix(n, std::vector<int>(n));
        int r = 0, c = 0, dr = 0, dc = 1;
        for (int value = 1; value <= n * n; ++value) {
            matrix[r][c] = value;
            int a = r + dr, b = c + dc;
            if (a < 0 || b < 0 || a == n || b == n || matrix[a][b] != 0) {
                int t = dr;
                dr = dc;
                dc = -t;
            }
            r += dr;
            c += dc;
        }
        return matrix;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(n) {
  const M = [...Array(n)].map(() => new Array(n).fill('')), W = { '0,1': 'right', '1,0': 'down', '0,-1': 'left', '-1,0': 'up' }; let r = 0, c = 0, x = 0, y = 1; A.step('Begin at the top left and go right.', A.grid('matrix', M)); for (let v = 1; v <= n * n; v++) { M[r][c] = v; const a = r + x, b = c + y, t = M[a]?.[b] !== ''; const o = [r, c]; if (t) [x, y] = [y, -x || 0]; A.step(`Write ${v}${v === n * n ? '' : t ? `; the way is blocked, turn: ${W[`${x},${y}`]}` : ''}.`, A.grid('matrix', M, { hl: { [o.join(',')]: t ? 'alt' : 'cur' } })); r += x; c += y; } A.step('All cells are filled.', A.grid('Result', M));
}
A.scenario('Four rows', 'n = 4', () => run(4));
A.scenario('Three rows', 'n = 3', () => run(3));
""",
        ),
        dict(
            name='Shrinking boundaries',
            idea='Walk the four shrinking boundaries clockwise, writing 1, 2, 3, … as you go.',
            approach=r"""
**Boundaries.** Fill the top row left→right, right column top→bottom, bottom row right→left, left column bottom→top; shrink and repeat.

* Time: **O(n²)** — each cell once.
* Space: **O(1)** — apart from the output.
""",
            code=r"""
class SpiralMatrixII {
public:
    std::vector<std::vector<int>> generateMatrix(int n) {
        std::vector<std::vector<int>> m(n, std::vector<int>(n));
        int top = 0, bottom = n - 1, left = 0, right = n - 1, v = 1;
        while (v <= n * n) {
            for (int c = left; c <= right; ++c) m[top][c] = v++;
            ++top;
            for (int r = top; r <= bottom; ++r) m[r][right] = v++;
            --right;
            for (int c = right; c >= left; --c) m[bottom][c] = v++;
            --bottom;
            for (int r = bottom; r >= top; --r) m[r][left] = v++;
            ++left;
        }
        return m;
    }
};
""",
            trace=r"""
function run(n) {
  const m = [...Array(n)].map(() => new Array(n).fill('')); let top = 0, bottom = n - 1, left = 0, right = n - 1, v = 1;
  const put = (r, c, dir) => { m[r][c] = v++; A.step(`Walk ${dir}: write ${m[r][c]}.`, A.grid('matrix', m, { hl: { [`${r},${c}`]: 'cur' } })); };
  while (v <= n * n) {
    for (let c = left; c <= right; c++) put(top, c, 'right'); top++;
    for (let r = top; r <= bottom; r++) put(r, right, 'down'); right--;
    for (let c = right; c >= left; c--) put(bottom, c, 'left'); bottom--;
    for (let r = bottom; r >= top; r--) put(r, left, 'up'); left++;
  }
  A.step('The spiral is complete.', A.grid('matrix', m));
}
A.scenario('n = 4', '4 × 4 spiral', () => run(4));
""",
        ),
    ],
)
