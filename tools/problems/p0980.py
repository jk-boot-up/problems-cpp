"""980. Unique Paths III"""

PROBLEM = dict(
    num=980,
    slug='unique-paths-iii',
    title='Unique Paths III',
    diff='Hard',
    topic='Backtracking',
    spec=r"""
In the grid, 1 is the start, 2 the end, 0 a free cell and -1 an obstacle. Return the number of paths from start to end (moving in four directions) that visit every cell without an obstacle exactly once.

**Example**
```
[[1,0,0,0],[0,0,0,0],[0,0,2,-1]] → 2
[[1,0,0,0],[0,0,0,0],[0,0,0,2]]  → 4
[[0,1],[2,0]]                    → 0
```

**Constraints**
* at most `20` cells
""",
    test=r"""
static UniquePathsThree solution;

TEST(examples) {
    expectEqual(2, solution.uniquePathsIII({{1, 0, 0, 0}, {0, 0, 0, 0}, {0, 0, 2, -1}}));
    expectEqual(4, solution.uniquePathsIII({{1, 0, 0, 0}, {0, 0, 0, 0}, {0, 0, 0, 2}}));
    expectEqual(0, solution.uniquePathsIII({{0, 1}, {2, 0}}));
}
""",
    versions=[
        dict(
            name='Memoize visited sets',
            idea='Different walks can visit the same cells and end at the same place; count their continuations once.',
            approach=r"""
**Bit mask DP.** The state is the current cell and the set of visited cells as bits. The number of ways to complete the path depends only on this state.

* Time: **O(4 · N · 2^N)** — `N` cells, all sets in the worst case.
* Space: **O(N · 2^N)** — only reached states are stored.
""",
            code=r"""
class UniquePathsThree {
    MyHashMap<int, int> memo;
    std::vector<std::vector<int>> grid;
    int all = 0;

public:
    int uniquePathsIII(const std::vector<std::vector<int>>& grid) {
        this->grid = grid;
        memo = {};
        all = 0;
        int start = 0;
        for (int i = 0; i < std::ssize(grid) * std::ssize(grid[0]); ++i) {
            int x = grid[i / std::ssize(grid[0])][i % std::ssize(grid[0])];
            if (x >= 0) all |= 1 << i;
            if (x == 1) start = i;
        }
        return ways(start, 1 << start);
    }

private:
    int ways(int cell, int seen) {
        int m = std::ssize(grid), n = std::ssize(grid[0]), r = cell / n, c = cell % n;
        if (grid[r][c] == 2) return seen == all ? 1 : 0;
        int key = (seen << 5) | cell;
        if (memo.contains(key)) return memo.at(key);
        int sum = 0;
        std::vector<std::vector<int>> next = {{r + 1, c}, {r - 1, c}, {r, c + 1}, {r, c - 1}};
        for (const std::vector<int>& p : next) {
            if (p[0] < 0 || p[1] < 0 || p[0] == m || p[1] == n) continue;
            int to = p[0] * n + p[1];
            if (((all >> to) & 1) == 1 && ((seen >> to) & 1) == 0) sum += ways(to, seen | (1 << to));
        }
        memo[key] = sum;
        return sum;
    }
};
""",
            tc='exp',
            sc='exp',
            trace=r"""
function run(G) {
  const m = G.length, n = G[0].length, F = G.flat(), all = F.reduce((s, x, i) => s | (x >= 0 ? 1 << i : 0), 0), M = new Map(); let hit = 0, shown = 0; const V = (s, c, k) => A.grid('visited cells', G.map((r, i) => r.map((x, j) => (x === -1 ? '✕' : x === 1 ? 'S' : x === 2 ? 'E' : ''))), { hl: { ...Object.fromEntries(F.map((_, i) => [`${Math.floor(i / n)},${i % n}`, s >> i & 1 ? 'sel' : ''])), [`${Math.floor(c / n)},${c % n}`]: k } }); const st = F.indexOf(1); A.step('A state is the set of visited cells and the current one.', V(1 << st, st, 'cur')); const f = (c, s) => { if (F[c] === 2) return s === all ? 1 : 0; const k = s * 32 + c; if (M.has(k)) { hit++; if (shown++ < 45) A.step(`This state is known: ${M.get(k)} way${M.get(k) === 1 ? '' : 's'}.`, V(s, c, 'alt'), A.vars({ states: M.size })); return M.get(k); } let t = 0; const r = Math.floor(c / n), q = c % n; for (const [a, b] of [[r + 1, q], [r - 1, q], [r, q + 1], [r, q - 1]]) { if (a < 0 || b < 0 || a >= m || b >= n) continue; const z = a * n + b; if (all >> z & 1 && !(s >> z & 1)) t += f(z, s | 1 << z); } M.set(k, t); if (shown++ < 45) A.step(`From here, ${t} way${t === 1 ? '' : 's'} to finish.`, V(s, c, t ? 'ok' : 'bad'), A.vars({ states: M.size })); return t; }; const w = f(st, 1 << st); A.step(`${M.size} states, ${hit} looked up again: ${w} paths.`, A.text('Result', w, 'ok'));
}
A.scenario('No obstacles', '3 × 4', () => run([[1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 2]]));
""",
        ),
        dict(
            name='Walk and count the free cells',
            idea='Mark cells while walking; a path counts if the end is reached when no free cell is left.',
            approach=r"""
**Backtracking.** Block a cell when entering it and free it when leaving. `left` is the number of steps still needed to visit everything. At the end cell, the path is complete exactly if `left` is 0.

* Time: **O(3^(m · n))** — at most three ways on from each cell.
* Space: **O(m · n)** — recursion depth.
""",
            code=r"""
class UniquePathsThree {
public:
    int uniquePathsIII(std::vector<std::vector<int>> grid) {
        int left = 0, r = 0, c = 0;
        for (int i = 0; i < std::ssize(grid); ++i) {
            for (int j = 0; j < std::ssize(grid[0]); ++j) {
                if (grid[i][j] >= 0) ++left;
                if (grid[i][j] == 1) {
                    r = i;
                    c = j;
                }
            }
        }
        return walk(grid, r, c, left - 1);
    }

private:
    int walk(std::vector<std::vector<int>>& g, int r, int c, int left) {
        if (r < 0 || c < 0 || r == std::ssize(g) || c == std::ssize(g[0]) || g[r][c] < 0) return 0;
        if (g[r][c] == 2) return left == 0 ? 1 : 0;
        int before = g[r][c];
        g[r][c] = -1;
        int paths = walk(g, r + 1, c, left - 1) + walk(g, r - 1, c, left - 1) + walk(g, r, c + 1, left - 1) +
                    walk(g, r, c - 1, left - 1);
        g[r][c] = before;
        return paths;
    }
};
""",
            trace=r"""
function run(G) {
  const R = G.length, C = G[0].length; let s, n = 0, k = 0, dead = 0; G.forEach((r, i) => r.forEach((x, j) => { if (x >= 0) n++; if (x === 1) s = [i, j]; })); const S = G.map(r => r.map(x => (x === -1 ? '✕' : x === 1 ? 'S' : x === 2 ? 'E' : ''))), P = []; const V = c => A.grid('grid', S.map((r, i) => r.map((x, j) => { const p = P.findIndex(q => q[0] === i && q[1] === j); return p > 0 && x !== 'E' ? p : x; })), { hl: Object.fromEntries(P.map((q, i) => [q.join(','), i === P.length - 1 ? c : 'sel'])) }); A.step(`${n} cells must be visited, from S to E.`, V('cur')); (function f(i, j) { if (i < 0 || j < 0 || i >= R || j >= C || G[i][j] < 0 || P.some(p => p[0] === i && p[1] === j)) return false; P.push([i, j]); if (G[i][j] === 2) { const ok = P.length === n; if (ok) k++; else dead++; if (ok || dead <= 12) A.step(ok ? `All ${n} cells visited: path number ${k}.` : `The end is reached too early, after ${P.length} of ${n} cells.`, V(ok ? 'ok' : 'bad'), A.vars({ paths: k })); P.pop(); return true; } let any = false; for (const [a, b] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) any = f(i + a, j + b) || any; if (!any && ++dead <= 12) A.step(`Dead end after ${P.length} cells: go back.`, V('bad'), A.vars({ paths: k })); P.pop(); return true; })(...s); A.step(`${k} paths.`, A.text('Result', k, 'ok'));
}
A.scenario('One obstacle', '3 × 4', () => run([[1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 2, -1]]));
A.scenario('No path possible', '2 × 2', () => run([[0, 1], [2, 0]]));
""",
        ),
    ],
)
