"""329. Longest Increasing Path in a Matrix"""

PROBLEM = dict(
    num=329,
    slug='longest-increasing-path-in-a-matrix',
    title='Longest Increasing Path in a Matrix',
    diff='Hard',
    topic='Graph General',
    spec=r"""
Return the length of the longest strictly increasing path in an integer matrix, moving up, down, left or right.

**Example**
```
[[9,9,4],[6,6,8],[2,1,1]] → 4   (1 → 2 → 6 → 9)
```

**Constraints**
* `1 <= m, n <= 200`
""",
    test=r"""
static LongestIncreasingPath solution;

TEST(examples) {
    expectEqual(4, solution.longestIncreasingPath({{9, 9, 4}, {6, 6, 8}, {2, 1, 1}}));
    expectEqual(4, solution.longestIncreasingPath({{3, 4, 5}, {3, 2, 6}, {2, 2, 1}}));
    expectEqual(1, solution.longestIncreasingPath({{1}}));
}
""",
    versions=[
        dict(
            name='Search without memory',
            idea='Follow all increasing paths from every cell.',
            approach=r"""
**Plain depth-first search.** The path length from a cell is 1 plus the best of its larger neighbours. No visited marks are needed because values must rise. The length of a cell is computed again for each path that leads to it.

* Time: **O(m · n · 2^(m+n))** — the number of rising paths can grow exponentially.
* Space: **O(m · n)** — longest path as recursion depth.
""",
            code=r"""
class LongestIncreasingPath {
public:
    int longestIncreasingPath(const std::vector<std::vector<int>>& matrix) {
        int best = 0;
        for (int r = 0; r < std::ssize(matrix); ++r)
            for (int c = 0; c < std::ssize(matrix[0]); ++c) best = std::max(best, longest(matrix, r, c, LLONG_MIN));
        return best;
    }

private:
    int longest(const std::vector<std::vector<int>>& matrix, int r, int c, long long previous) {
        if (r < 0 || c < 0 || r == std::ssize(matrix) || c == std::ssize(matrix[0]) || matrix[r][c] <= previous)
            return 0;
        int value = matrix[r][c];
        int vertical = std::max(longest(matrix, r - 1, c, value), longest(matrix, r + 1, c, value));
        int horizontal = std::max(longest(matrix, r, c - 1, value), longest(matrix, r, c + 1, value));
        return 1 + std::max(vertical, horizontal);
    }
};
""",
            tc='exp',
            sc='n2',
            trace=r"""
function run(M) {
  let b = 0, w = 0; A.step('Try every cell as the start.', A.grid('matrix', M)); const f = (r, c) => { w++; let B = []; for (const [a, d] of [[r - 1, c], [r + 1, c], [r, c - 1], [r, c + 1]]) if (M[a]?.[d] > M[r][c]) { const p = f(a, d); if (p.length > B.length) B = p; } return [[r, c], ...B]; }; M.forEach((q, r) => q.forEach((x, c) => { const p = f(r, c), n = p.length > b; b = Math.max(b, p.length); A.step(`From ${x} at (${r}, ${c}): ${p.map(([i, j]) => M[i][j]).join(' → ')}, length ${p.length}${n ? ', a new maximum' : ''}.`, A.grid('matrix', M, { hl: { ...Object.fromEntries(p.map(k => [k.join(','), n ? 'ok' : 'sel'])), [`${r},${c}`]: 'cur' } }), A.vars({ best: b, 'cells visited': w })); })); A.step(`Longest path: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Path around the corner', '[[9,9,4],[6,6,8],[2,1,1]]', () => run([[9, 9, 4], [6, 6, 8], [2, 1, 1]]));
A.scenario('Diagonal is not allowed', '[[3,4,5],[3,2,6],[2,2,1]]', () => run([[3, 4, 5], [3, 2, 6], [2, 2, 1]]));
""",
        ),
        dict(
            name='Memoized DFS',
            idea='DFS from each cell with memoization: the longest path from a cell is 1 + the best path from a larger neighbour.',
            approach=r"""
**Memo DFS.** `len(r, c) = 1 + max(len(neighbour))` over neighbours with a larger value. Strictly increasing paths cannot cycle, so the
memo is safe; each cell is computed once.

* Time: **O(m·n)** — each cell computed once, four neighbours each.
* Space: **O(m·n)** — the memo and the recursion depth.
""",
            code=r"""
class LongestIncreasingPath {
    inline static const std::vector<std::vector<int>> DIRS = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};

public:
    int longestIncreasingPath(const std::vector<std::vector<int>>& matrix) {
        int m = std::ssize(matrix), n = std::ssize(matrix[0]), best = 0;
        std::vector<std::vector<int>> memo(m, std::vector<int>(n));
        for (int r = 0; r < m; ++r) {
            for (int c = 0; c < n; ++c) best = std::max(best, dfs(matrix, r, c, memo));
        }
        return best;
    }

private:
    int dfs(const std::vector<std::vector<int>>& g, int r, int c, std::vector<std::vector<int>>& memo) {
        if (memo[r][c] != 0) return memo[r][c];
        int best = 1;
        for (const std::vector<int>& d : DIRS) {
            int nr = r + d[0], nc = c + d[1];
            if (nr >= 0 && nr < std::ssize(g) && nc >= 0 && nc < std::ssize(g[0]) && g[nr][nc] > g[r][c]) {
                best = std::max(best, 1 + dfs(g, nr, nc, memo));
            }
        }
        return memo[r][c] = best;
    }
};
""",
            trace=r"""
function run(g) {
  const m = g.length, n = g[0].length, memo = g.map(r => r.map(() => ''));
  const dfs = (r, c) => {
    if (memo[r][c] !== '') return memo[r][c];
    let best = 1;
    for (const [dr, dc] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const a = r + dr, b = c + dc; if (a >= 0 && a < m && b >= 0 && b < n && g[a][b] > g[r][c]) best = Math.max(best, 1 + dfs(a, b)); }
    memo[r][c] = best;
    A.step(`From (${r},${c}) = ${g[r][c]}, the longest increasing path has ${best} cell${best > 1 ? 's' : ''}. Remember it.`, A.grid('matrix', g, { hl: { [`${r},${c}`]: 'cur' } }), A.grid('memo (longest path from here)', memo, { hl: { [`${r},${c}`]: 'ok' } }));
    return best;
  };
  let best = 0; for (let r = 0; r < m; r++) for (let c = 0; c < n; c++) best = Math.max(best, dfs(r, c));
  A.step(`The longest increasing path has ${best} cells. Each cell was computed only once.`, A.text('Result', best, 'ok'));
}
A.scenario('Classic', '[[9,9,4],[6,6,8],[2,1,1]]', () => run([[9, 9, 4], [6, 6, 8], [2, 1, 1]]));
""",
        ),
    ],
)
