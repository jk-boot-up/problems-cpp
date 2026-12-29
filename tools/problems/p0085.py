"""85. Maximal Rectangle"""

PROBLEM = dict(
    num=85,
    slug='maximal-rectangle',
    title='Maximal Rectangle',
    diff='Hard',
    topic='Stack',
    spec=r"""
Given a binary matrix of `'0'` and `'1'`, return the area of the largest rectangle containing only `'1'`s.

**Example**
```
1 0 1 0 0
1 0 1 1 1
1 1 1 1 1
1 0 0 1 0   → 6
```

**Constraints**
* `1 <= rows, cols <= 200`
""",
    test=r"""
static MaximalRectangle solution;

static std::vector<std::string> m(const std::vector<std::string>& rows) { return rows; }

TEST(example) { expectEqual(6, solution.maximalRectangle(m({"10100", "10111", "11111", "10010"}))); }

TEST(small) {
    expectEqual(0, solution.maximalRectangle(m({"0"})));
    expectEqual(1, solution.maximalRectangle(m({"1"})));
}
""",
    versions=[
        dict(
            name='Widths from the right',
            idea='For each lower right corner, go up and keep the smallest width.',
            approach=r"""
**Direct search.** `width[r][c]` counts the ones to the left, including the cell. With the lower right corner at `(r, c)`, go up row by row; the narrowest row limits the rectangle.

* Time: **O(m² · n)** — up to `m` steps upwards per cell.
* Space: **O(m · n)** — the widths.
""",
            code=r"""
class MaximalRectangle {
public:
    int maximalRectangle(const std::vector<std::string>& matrix) {
        int m = std::ssize(matrix), n = std::ssize(matrix[0]), best = 0;
        std::vector<std::vector<int>> width(m, std::vector<int>(n));
        for (int r = 0; r < m; ++r) {
            for (int c = 0; c < n; ++c) {
                if (matrix[r][c] == '0') continue;
                width[r][c] = c == 0 ? 1 : width[r][c - 1] + 1;
                int narrow = n;
                for (int top = r; top >= 0 && width[top][c] > 0; --top) {
                    narrow = std::min(narrow, width[top][c]);
                    best = std::max(best, narrow * (r - top + 1));
                }
            }
        }
        return best;
    }
};
""",
            tc='n3',
            sc='n2',
            trace=r"""
function run(M) {
  M = M.map(r => [...r].map(Number)); const W = M.map(r => r.map(() => 0)), n = M[0].length; let b = 0; A.step('Count the ones to the left for each cell.', A.grid('matrix', M)); M.forEach((q, r) => q.forEach((x, c) => { if (!x) return; W[r][c] = c ? W[r][c - 1] + 1 : 1; let k = n, B = [0, 0, 0]; for (let t = r; t >= 0 && W[t][c]; t--) { k = Math.min(k, W[t][c]); const a = k * (r - t + 1); if (a > B[0]) B = [a, k, r - t + 1]; } const o = B[0] > b; b = Math.max(b, B[0]); const H = {}; for (let i = 0; i < B[2]; i++) for (let j = 0; j < B[1]; j++) H[`${r - i},${c - j}`] = o ? 'ok' : 'cur'; A.step(`Corner (${r}, ${c}): largest is ${B[2]} high and ${B[1]} wide, area ${B[0]}.`, A.grid('matrix', M, { hl: H }), A.grid('width', W, { hl: { [`${r},${c}`]: 'cur' } }), A.vars({ best: b })); })); A.step(`Largest area ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Two rows, three columns', '4 × 5', () => run(['10100', '10111', '11111', '10010']));
A.scenario('One long row', '2 × 4', () => run(['0100', '1111']));
""",
        ),
        dict(
            name='Row histograms + monotonic stack',
            idea='Each row turns the matrix above it into a histogram; reuse the largest-rectangle-in-histogram stack per row.',
            approach=r"""
**Histogram per row.** `heights[c]` counts consecutive `'1'`s ending at the current row in column `c` (reset to 0 on `'0'`). After each
row, the largest rectangle in that histogram is the best rectangle whose bottom edge is this row.

* Time: **O(m·n)** — each row costs O(n) for the stack.
* Space: **O(n)** — the heights and the stack.
""",
            code=r"""
class MaximalRectangle {
public:
    int maximalRectangle(const std::vector<std::string>& matrix) {
        int n = std::ssize(matrix[0]), best = 0;
        std::vector<int> heights(n);
        for (const std::string& row : matrix) {
            for (int c = 0; c < n; ++c) heights[c] = row[c] == '1' ? heights[c] + 1 : 0;
            best = std::max(best, largest(heights));
        }
        return best;
    }

private:
    static int largest(const std::vector<int>& h) {
        std::stack<int> stack;
        int best = 0;
        for (int i = 0; i <= std::ssize(h); ++i) {
            int cur = i == std::ssize(h) ? 0 : h[i];
            while (!stack.empty() && h[stack.top()] > cur) {
                int height = h[stack.top()];
                stack.pop();
                int left = stack.empty() ? -1 : stack.top();
                best = std::max(best, height * (i - left - 1));
            }
            stack.push(i);
        }
        return best;
    }
};
""",
            trace=r"""
function run(rows) {
  const n = rows[0].length, h = new Array(n).fill(0); let best = 0;
  const largest = a => { let b = 0, span = null; for (let l = 0; l < a.length; l++) { let mn = Infinity; for (let r = l; r < a.length; r++) { mn = Math.min(mn, a[r]); if (mn * (r - l + 1) > b) { b = mn * (r - l + 1); span = [l, r, mn]; } } } return [b, span]; };
  rows.forEach((row, i) => {
    for (let c = 0; c < n; c++) h[c] = row[c] === '1' ? h[c] + 1 : 0;
    const [area, span] = largest(h); best = Math.max(best, area);
    const hl = {}; if (span) for (let x = i - span[2] + 1; x <= i; x++) for (let y = span[0]; y <= span[1]; y++) hl[`${x},${y}`] = 'ok';
    A.step(`Row ${i}: column heights of 1s ending here are [${h}]. The largest rectangle in this histogram has area ${area}. Best: ${best}.`, A.grid('matrix', rows.map(r => [...r]), { hl: { ...Object.fromEntries(rows.flatMap((r, x) => [...r].map((ch, y) => [`${x},${y}`, x > i ? 'dim' : ch === '1' ? 'sel' : '']))), ...hl } }), A.arr('heights', h));
  });
  A.step(`The largest all-ones rectangle has area ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('Classic', '4 × 5 matrix', () => run(['10100', '10111', '11111', '10010']));
""",
        ),
    ],
)
