"""221. Maximal Square"""

PROBLEM = dict(
    num=221,
    slug='maximal-square',
    title='Maximal Square',
    diff='Medium',
    topic='Multidimensional DP',
    spec=r"""
Given an `m × n` binary matrix of `'0'` and `'1'`, return the **area** of the largest square containing only `'1'`s.

**Example**
```
1 0 1 0 0
1 0 1 1 1
1 1 1 1 1
1 0 0 1 0   → 4
```

**Constraints**
* `1 <= m, n <= 300`
""",
    test=r"""
static MaximalSquare solution;

static std::vector<std::string> m(const std::vector<std::string>& rows) { return rows; }

TEST(example) { expectEqual(4, solution.maximalSquare(m({"10100", "10111", "11111", "10010"}))); }

TEST(small) {
    expectEqual(1, solution.maximalSquare(m({"01", "10"})));
    expectEqual(0, solution.maximalSquare(m({"0"})));
}

TEST(full) { expectEqual(9, solution.maximalSquare(m({"111", "111", "111"}))); }
""",
    versions=[
        dict(
            name='Widths from the right',
            idea='Know how many ones end at each cell, then go up row by row.',
            approach=r"""
**Lower right corners.** `width[r][c]` is the number of consecutive ones to the left, including the cell. For a square with its lower right corner at `(r, c)`, go up and keep the smallest width. With `h` rows, a square of side `h` is possible as long as this width is at least `h`.

* Time: **O(m² · n)** — up to `m` steps upwards for each cell.
* Space: **O(m · n)** — the widths.
""",
            code=r"""
class MaximalSquare {
public:
    int maximalSquare(const std::vector<std::string>& matrix) {
        int m = std::ssize(matrix), n = std::ssize(matrix[0]), best = 0;
        std::vector<std::vector<int>> width(m, std::vector<int>(n));
        for (int r = 0; r < m; ++r) {
            for (int c = 0; c < n; ++c) {
                if (matrix[r][c] == '0') continue;
                width[r][c] = c == 0 ? 1 : width[r][c - 1] + 1;
                int narrow = n;
                for (int h = 1; h <= r + 1; ++h) {
                    narrow = std::min(narrow, width[r - h + 1][c]);
                    if (narrow < h) break;
                    best = std::max(best, h);
                }
            }
        }
        return best * best;
    }
};
""",
            tc='n3',
            sc='n2',
            trace=r"""
function run(M) {
  M = M.map(r => [...r].map(Number)); const n = M[0].length, W = M.map(r => r.map(() => 0)); let b = 0; A.step('Count the ones to the left for each cell.', A.grid('matrix', M)); M.forEach((q, r) => q.forEach((x, c) => { if (!x) return; W[r][c] = c ? W[r][c - 1] + 1 : 1; let k = n, h = 1; for (; h <= r + 1; h++) { k = Math.min(k, W[r - h + 1][c]); if (k < h) break; } h--; const o = h > b; b = Math.max(b, h); const H = {}; for (let i = 0; i < h; i++) for (let j = 0; j < h; j++) H[`${r - i},${c - j}`] = o ? 'ok' : 'cur'; A.step(`Corner (${r}, ${c}): width ${W[r][c]}, largest side ${h}.`, A.grid('matrix', M, { hl: H }), A.grid('width', W, { hl: { [`${r},${c}`]: 'cur' } }), A.vars({ side: b })); })); A.step(`Largest area ${b * b}.`, A.text('Result', b * b, 'ok'));
}
A.scenario('Side 2', '4 × 5', () => run(['10100', '10111', '11111', '10010']));
A.scenario('Side 3', '3 × 4', () => run(['1110', '1111', '1111']));
""",
        ),
        dict(
            name='DP on square sides',
            idea='side[i][j] = 1 + min(top, left, top-left): a square is limited by its smallest neighbouring square.',
            approach=r"""
**Side lengths.** `side[i][j]` is the largest all-ones square whose bottom-right corner is `(i, j)`. For a `'1'` it is
`1 + min(side[i-1][j], side[i][j-1], side[i-1][j-1])`; for a `'0'` it is 0. Track the maximum side and return its square.

* Time: **O(m·n)** — each cell once.
* Space: **O(m·n)** — the side table (one row would also do).
""",
            code=r"""
class MaximalSquare {
public:
    int maximalSquare(const std::vector<std::string>& matrix) {
        int m = std::ssize(matrix), n = std::ssize(matrix[0]), best = 0;
        std::vector<std::vector<int>> side(m + 1, std::vector<int>(n + 1));
        for (int i = 1; i <= m; ++i) {
            for (int j = 1; j <= n; ++j) {
                if (matrix[i - 1][j - 1] == '1') {
                    side[i][j] = 1 + std::min(side[i - 1][j - 1], std::min(side[i - 1][j], side[i][j - 1]));
                    best = std::max(best, side[i][j]);
                }
            }
        }
        return best * best;
    }
};
""",
            trace=r"""
function run(rows) {
  const m = rows.length, n = rows[0].length, side = [...Array(m)].map(() => new Array(n).fill(''));
  let best = 0, bi = 0, bj = 0;
  const view = (msg, i, j, extra = {}) => A.step(msg, A.grid('matrix', rows.map(r => [...r]), { hl: rows.flatMap((r, x) => [...r].map((c, y) => [`${x},${y}`, c === '1' ? 'sel' : 'dim'])).concat(Object.entries(extra)) }), A.grid('side of best square ending here', side, { hl: i >= 0 ? { [`${i},${j}`]: 'cur' } : {} }), A.vars({ bestSide: best }));
  view('For each 1, compute the side of the largest all-ones square whose bottom-right corner is that cell.', -1, -1);
  for (let i = 0; i < m; i++) for (let j = 0; j < n; j++) {
    if (rows[i][j] === '0') { side[i][j] = 0; continue; }
    const up = i ? +side[i - 1][j] : 0, left = j ? +side[i][j - 1] : 0, diag = i && j ? +side[i - 1][j - 1] : 0;
    side[i][j] = 1 + Math.min(up, left, diag);
    if (side[i][j] > best) { best = side[i][j]; bi = i; bj = j; }
    if (side[i][j] > 1 || (i + j) % 3 === 0) view(`(${i},${j}): 1 + min(above ${up}, left ${left}, diagonal ${diag}) = ${side[i][j]}.`, i, j);
  }
  const sq = {}; for (let x = bi - best + 1; x <= bi; x++) for (let y = bj - best + 1; y <= bj; y++) sq[`${x},${y}`] = 'ok';
  view(`The largest square has side ${best}, so its area is ${best * best}.`, bi, bj, sq);
  A.step(`Area: ${best * best}.`, A.text('Result', best * best, 'ok'));
}
A.scenario('Classic', '4 × 5 matrix', () => run(['10100', '10111', '11111', '10010']));
""",
        ),
    ],
)
