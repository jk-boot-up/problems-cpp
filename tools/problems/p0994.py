"""994. Rotting Oranges"""

PROBLEM = dict(
    num=994,
    slug='rotting-oranges',
    title='Rotting Oranges',
    diff='Medium',
    topic='Graph BFS',
    spec=r"""
In a grid, `0` is empty, `1` a fresh orange and `2` a rotten one. Every minute, fresh oranges next to (4-directionally) a rotten one
become rotten. Return the minutes until no fresh orange remains, or `-1` if that never happens.

**Example**
```
[[2,1,1],[1,1,0],[0,1,1]] → 4
[[2,1,1],[0,1,1],[1,0,1]] → -1
[[0,2]]                   → 0
```

**Constraints**
* `1 <= m, n <= 10`
""",
    test=r"""
static RottingOranges solution;

TEST(examples) {
    expectEqual(4, solution.orangesRotting({{2, 1, 1}, {1, 1, 0}, {0, 1, 1}}));
    expectEqual(-1, solution.orangesRotting({{2, 1, 1}, {0, 1, 1}, {1, 0, 1}}));
    expectEqual(0, solution.orangesRotting({{0, 2}}));
}
""",
    versions=[
        dict(
            name='Scan the grid every minute',
            idea='Search the whole grid for oranges that rotted in the last minute.',
            approach=r"""
**Simulation without a queue.** The value 2 means rotten at the beginning, 3 rotten after one minute, and so on. In minute `t`, go through all cells with the value `t + 2` and set their fresh neighbours to `t + 3`. The process ends when nothing changes. The input grid stores all marks.

* Time: **O((m · n)²)** — up to `m · n` minutes, each with a complete scan.
* Space: **O(1)** — the grid itself is changed.
""",
            code=r"""
class RottingOranges {
public:
    int orangesRotting(std::vector<std::vector<int>> grid) {
        int minutes = 0;
        while (spread(grid, minutes + 2)) ++minutes;
        for (const std::vector<int>& row : grid) {
            if (std::find(row.begin(), row.end(), 1) != row.end()) return -1;
        }
        return minutes;
    }

private:
    bool spread(std::vector<std::vector<int>>& grid, int rotten) {
        const int move[4][2] = {{-1, 0}, {1, 0}, {0, -1}, {0, 1}};
        bool changed = false;
        for (int r = 0; r < std::ssize(grid); ++r) {
            for (int c = 0; c < std::ssize(grid[0]); ++c) {
                if (grid[r][c] != rotten) continue;
                for (const auto& [dr, dc] : move) {
                    if (infect(grid, r + dr, c + dc, rotten + 1)) changed = true;
                }
            }
        }
        return changed;
    }

    bool infect(std::vector<std::vector<int>>& grid, int r, int c, int value) {
        if (r < 0 || c < 0 || r == std::ssize(grid) || c == std::ssize(grid[0]) || grid[r][c] != 1) return false;
        grid[r][c] = value;
        return true;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(G) {
  G = G.map(r => r.slice()); const H = f => Object.fromEntries(G.flatMap((r, i) => r.flatMap((x, j) => (f(x) ? [[`${i},${j}`, f(x)]] : [])))); A.step('2 is rotten, 1 is fresh.', A.grid('grid', G, { hl: H(x => (x === 2 ? 'bad' : '')) })); let t = 0; for (;; t++) { const N = []; G.forEach((r, i) => r.forEach((x, j) => { if (x === t + 2) for (const [a, b] of [[i - 1, j], [i + 1, j], [i, j - 1], [i, j + 1]]) if (G[a]?.[b] === 1) { G[a][b] = t + 3; N.push(1); } })); A.step(N.length ? `Minute ${t + 1}: scan for ${t + 2}. ${N.length} neighbour${N.length > 1 ? 's' : ''} become${N.length > 1 ? '' : 's'} ${t + 3}.` : `Scan for ${t + 2}: no fresh neighbour.`, A.grid('grid', G, { hl: H(x => (x === t + 3 ? 'cur' : x > 1 ? 'bad' : '')) }), A.vars({ minutes: N.length ? t + 1 : t })); if (!N.length) break; } const f = G.flat().filter(x => x === 1).length; A.step(f ? `${f} orange${f > 1 ? 's stay' : ' stays'} fresh.` : 'No orange is fresh.', A.grid('grid', G, { hl: H(x => (x === 1 ? 'ok' : '')) })); A.step(f ? 'Impossible.' : `${t} minutes.`, A.text('Result', f ? -1 : t, f ? 'bad' : 'ok'));
}
A.scenario('Four minutes', '3 × 3', () => run([[2, 1, 1], [1, 1, 0], [0, 1, 1]]));
A.scenario('Unreachable orange', '3 × 3', () => run([[2, 1, 1], [0, 1, 1], [1, 0, 1]]));
""",
        ),
        dict(
            name='Multi-source BFS',
            idea='Multi-source BFS: all rotten oranges spread together, one minute per BFS level.',
            approach=r"""
**BFS from every rotten orange at once.** Queue all rotten cells and count fresh ones. Each BFS level is one minute: rot the fresh
neighbours of the current level. At the end, any fresh orange left means `-1`.

* Time: **O(m·n)** — each cell is processed once.
* Space: **O(m·n)** — the queue.
""",
            code=r"""
class RottingOranges {
public:
    int orangesRotting(std::vector<std::vector<int>> grid) {
        int m = std::ssize(grid), n = std::ssize(grid[0]), fresh = 0;
        std::queue<std::vector<int>> queue;
        for (int r = 0; r < m; ++r) {
            for (int c = 0; c < n; ++c) {
                if (grid[r][c] == 2) queue.push({r, c});
                else if (grid[r][c] == 1) ++fresh;
            }
        }
        int minutes = 0;
        std::vector<std::vector<int>> dirs = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
        while (fresh > 0 && !queue.empty()) {
            ++minutes;
            for (int size = std::ssize(queue); size > 0; --size) {
                std::vector<int> cell = std::move(queue.front());
                queue.pop();
                for (const std::vector<int>& d : dirs) {
                    int r = cell[0] + d[0], c = cell[1] + d[1];
                    if (r >= 0 && r < m && c >= 0 && c < n && grid[r][c] == 1) {
                        grid[r][c] = 2;
                        --fresh;
                        queue.push({r, c});
                    }
                }
            }
        }
        return fresh == 0 ? minutes : -1;
    }
};
""",
            trace=r"""
function run(g0) {
  const g = g0.map(r => r.slice()), m = g.length, n = g[0].length; let q = [], fresh = 0;
  g.forEach((r, i) => r.forEach((v, j) => { if (v === 2) q.push([i, j]); else if (v === 1) fresh++; }));
  const view = (msg, now = []) => A.step(msg, A.grid('grid', g.map(r => r.map(v => (v === 0 ? '' : v === 1 ? '🍊' : '🟤'))), { hl: g.flatMap((r, i) => r.map((v, j) => [`${i},${j}`, now.some(([a, b]) => a === i && b === j) ? 'bad' : v === 2 ? 'dim' : v === 1 ? 'ok' : ''])) }), A.vars({ fresh }));
  view('Every rotten orange spreads at the same time. Each round of the BFS is one minute.');
  let minutes = 0;
  while (fresh && q.length) {
    minutes++; const nq = [];
    for (const [r, c] of q) for (const [dr, dc] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const a = r + dr, b = c + dc; if (a >= 0 && a < m && b >= 0 && b < n && g[a][b] === 1) { g[a][b] = 2; fresh--; nq.push([a, b]); } }
    q = nq;
    view(`Minute ${minutes}: ${nq.length} orange${nq.length === 1 ? '' : 's'} rot.`, nq);
  }
  A.step(fresh ? `${fresh} orange${fresh === 1 ? ' is' : 's are'} cut off and never rot: the answer is -1.` : `All oranges are rotten after ${minutes} minutes.`, A.text('Result', fresh ? -1 : minutes, fresh ? 'bad' : 'ok'));
}
A.scenario('Four minutes', '[[2,1,1],[1,1,0],[0,1,1]]', () => run([[2, 1, 1], [1, 1, 0], [0, 1, 1]]));
A.scenario('Unreachable orange', '[[2,1,1],[0,1,1],[1,0,1]]', () => run([[2, 1, 1], [0, 1, 1], [1, 0, 1]]));
""",
        ),
    ],
)
