"""120. Triangle"""

PROBLEM = dict(
    num=120,
    slug='triangle',
    title='Triangle',
    diff='Medium',
    topic='Multidimensional DP',
    spec=r"""
Given a `triangle` of numbers, return the minimum path sum from top to bottom. From row `i`, index `j`, you may move to index `j` or
`j + 1` of the next row.

**Example**
```
   2
  3 4
 6 5 7
4 1 8 3
Output: 11   (2 + 3 + 5 + 1)
```

**Constraints**
* `1 <= triangle.length <= 200`

**Follow-up:** O(n) extra space, n = number of rows.
""",
    test=r"""
static Triangle solution;

TEST(example) { expectEqual(11, solution.minimumTotal({{2}, {3, 4}, {6, 5, 7}, {4, 1, 8, 3}})); }

TEST(single) { expectEqual(-10, solution.minimumTotal({{-10}})); }
""",
    versions=[
        dict(
            name='Recursion',
            idea='From each number, go to both neighbours in the next row.',
            approach=r"""
**Direct translation.** The smallest sum from a number is its value plus the better way below. Inner numbers belong to many ways and are computed again each time.

* Time: **O(2ⁿ)** — `n` rows with two choices each.
* Space: **O(n)** — recursion depth.
""",
            code=r"""
class Triangle {
public:
    int minimumTotal(const std::vector<std::vector<int>>& triangle) { return best(triangle, 0, 0); }

private:
    int best(const std::vector<std::vector<int>>& triangle, int row, int i) {
        if (row == std::ssize(triangle)) return 0;
        return triangle[row][i] + std::min(best(triangle, row + 1, i), best(triangle, row + 1, i + 1));
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(T) {
  const n = T.length; let b = Infinity, B = null, c = 0; const G = T.map(r => [...r, ...new Array(n - r.length).fill('')]); A.step('Try all ways from the top to the bottom.', A.grid('triangle', G)); const f = (r, i, s, P) => { s += T[r][i]; P = [...P, i]; if (r === n - 1) { c++; const m = s < b; if (m) { b = s; B = P; } A.step(`${P.map((j, k) => T[k][j]).join(' + ')} = ${s}${m ? ', the best so far' : ''}.`, A.grid('triangle', G, { hl: Object.fromEntries(P.map((j, k) => [`${k},${j}`, m ? 'ok' : 'sel'])) }), A.vars({ ways: c, best: b })); return; } f(r + 1, i, s, P); f(r + 1, i + 1, s, P); }; f(0, 0, 0, []); A.step(`Smallest sum ${b}.`, A.grid('triangle', G, { hl: Object.fromEntries(B.map((j, k) => [`${k},${j}`, 'ok'])) }), A.text('Result', b, 'ok'));
}
A.scenario('Four rows', '[[2],[3,4],[6,5,7],[4,1,8,3]]', () => run([[2], [3, 4], [6, 5, 7], [4, 1, 8, 3]]));
""",
        ),
        dict(
            name='Bottom-up with one row',
            idea='Work from the bottom row up: each cell adds the cheaper of the two cells below it.',
            approach=r"""
**Bottom-up.** Copy the last row into `best`. For each row going up, `best[j] = row[j] + min(best[j], best[j + 1])`. Then `best[0]` is the answer.

* Time: **O(n²)** — every cell is processed once.
* Space: **O(n)** — one row of partial sums.
""",
            code=r"""
class Triangle {
public:
    int minimumTotal(const std::vector<std::vector<int>>& triangle) {
        int n = std::ssize(triangle);
        std::vector<int> best(n + 1);
        for (int i = n - 1; i >= 0; --i) {
            const std::vector<int>& row = triangle[i];
            for (int j = 0; j <= i; ++j) {
                best[j] = row[j] + std::min(best[j], best[j + 1]);
            }
        }
        return best[0];
    }
};
""",
            trace=r"""
function run(tri) {
  const n = tri.length, W = n, g = tri.map(r => r.concat(new Array(W - r.length).fill(''))), best = new Array(n + 1).fill(0);
  const view = (msg, i, j) => A.step(msg, A.grid('triangle', g, { hl: { ...(i >= 0 ? { [`${i},${j}`]: 'cur' } : {}), ...(i >= 0 && i + 1 < n ? { [`${i + 1},${j}`]: 'sel', [`${i + 1},${j + 1}`]: 'sel' } : {}) } }), A.arr('best (from below)', best.slice(0, n)));
  view('Work upward. Below the last row, every path costs 0.', -1, 0);
  for (let i = n - 1; i >= 0; i--) for (let j = 0; j <= i; j++) {
    const m = Math.min(best[j], best[j + 1]); best[j] = tri[i][j] + m; g[i][j] = `${tri[i][j]}→${best[j]}`;
    view(`Row ${i}, position ${j}: ${tri[i][j]} plus the cheaper of the two below (${m}) = ${best[j]}.`, i, j);
  }
  A.step(`The minimum path sum is ${best[0]}.`, A.text('Result', best[0], 'ok'));
}
A.scenario('Four rows', '[[2],[3,4],[6,5,7],[4,1,8,3]]', () => run([[2], [3, 4], [6, 5, 7], [4, 1, 8, 3]]));
""",
        ),
    ],
)
