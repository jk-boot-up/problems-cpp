"""417. Pacific Atlantic Water Flow"""

PROBLEM = dict(
    num=417,
    slug='pacific-atlantic-water-flow',
    title='Pacific Atlantic Water Flow',
    diff='Medium',
    topic='Graph General',
    spec=r"""
Rain flows from a cell to a 4-directional neighbour of **equal or lower** height. The Pacific touches the top and left edges, the
Atlantic the bottom and right edges. Return all cells from which water can reach **both** oceans.

**Example**
```
heights = [[1,2,2,3,5],[3,2,3,4,4],[2,4,5,3,1],[6,7,1,4,5],[5,1,1,2,4]]
→ [[0,4],[1,3],[1,4],[2,2],[3,0],[3,1],[4,0]]
```

**Constraints**
* `1 <= m, n <= 200`
""",
    test=r"""
static PacificAtlanticWaterFlow solution;

TEST(example) {
    std::vector<std::vector<int>> h = {
        {1, 2, 2, 3, 5}, {3, 2, 3, 4, 4}, {2, 4, 5, 3, 1}, {6, 7, 1, 4, 5}, {5, 1, 1, 2, 4}};
    expectEqual({{0, 4}, {1, 3}, {1, 4}, {2, 2}, {3, 0}, {3, 1}, {4, 0}}, solution.pacificAtlantic(h));
}

TEST(single) { expectEqual({{0, 0}}, solution.pacificAtlantic({{1}})); }
""",
    versions=[
        dict(
            name='Search from every cell',
            idea='Let water flow from each cell and see which oceans it reaches.',
            approach=r"""
**Brute force.** A depth-first search follows neighbours that are not higher. If it reaches the upper or left border, the Pacific is reached; the lower or right border belongs to the Atlantic. Each start needs its own marks.

* Time: **O((m · n)²)** — one search per cell.
* Space: **O(m · n)** — marks and recursion.
""",
            code=r"""
class PacificAtlanticWaterFlow {
public:
    std::vector<std::vector<int>> pacificAtlantic(const std::vector<std::vector<int>>& heights) {
        std::vector<std::vector<int>> out;
        for (int r = 0; r < std::ssize(heights); ++r)
            for (int c = 0; c < std::ssize(heights[0]); ++c) {
                std::vector<std::vector<bool>> seen(heights.size(), std::vector<bool>(heights[0].size()));
                if (flow(heights, r, c, seen) == 3) out.push_back({r, c});
            }
        return out;
    }

private:
    int flow(const std::vector<std::vector<int>>& h, int r, int c, std::vector<std::vector<bool>>& seen) {
        seen[r][c] = true;
        int oceans = r == 0 || c == 0 ? 1 : 0;
        if (r == std::ssize(h) - 1 || c == std::ssize(h[0]) - 1) oceans |= 2;
        for (const std::vector<int>& d : std::vector<std::vector<int>>{{-1, 0}, {1, 0}, {0, -1}, {0, 1}}) {
            int a = r + d[0], b = c + d[1];
            if (a < 0 || b < 0 || a == std::ssize(h) || b == std::ssize(h[0]) || seen[a][b] || h[a][b] > h[r][c])
                continue;
            oceans |= flow(h, a, b, seen);
        }
        return oceans;
    }
};
""",
            tc='n3',
            sc='n2',
            trace=r"""
function run(H) {
  const m = H.length, n = H[0].length, D = {}; let k = 0; A.step('Water flows to neighbours that are not higher.', A.grid('heights', H)); for (let r = 0; r < m; r++) for (let c = 0; c < n; c++) { const S = {}; const f = (x, y) => { S[`${x},${y}`] = 'sel'; let o = !x || !y ? 1 : 0; if (x === m - 1 || y === n - 1) o |= 2; for (const [a, b] of [[x - 1, y], [x + 1, y], [x, y - 1], [x, y + 1]]) if (H[a]?.[b] <= H[x][y] && !S[`${a},${b}`]) o |= f(a, b); return o; }; const o = f(r, c); if (o === 3) { D[`${r},${c}`] = 'ok'; k++; } A.step(`From (${r}, ${c}): ${o === 3 ? 'both oceans' : o === 1 ? 'only the Pacific' : o === 2 ? 'only the Atlantic' : 'no ocean'}.`, A.grid('heights', H, { hl: { ...S, [`${r},${c}`]: 'cur' } }), A.grid('both oceans', H, { hl: D })); } A.step(`${k} cells reach both.`, A.grid('Result', H, { hl: D }));
}
A.scenario('Hill in the middle', '3 × 4 heights', () => run([[1, 2, 2, 3], [3, 2, 4, 4], [2, 4, 1, 1]]));
""",
        ),
        dict(
            name='Reverse BFS from both oceans',
            idea="Flow backwards: climb uphill from each ocean's border; cells reached from both oceans are the answer.",
            approach=r"""
**Reverse the flow.** From every Pacific border cell, BFS to neighbours that are **higher or equal** (water could flow down from them);
do the same for the Atlantic. Return the cells marked by both searches.

* Time: **O(m·n)** — two BFS passes.
* Space: **O(m·n)** — two visited grids.
""",
            code=r"""
class PacificAtlanticWaterFlow {
public:
    std::vector<std::vector<int>> pacificAtlantic(const std::vector<std::vector<int>>& heights) {
        int m = std::ssize(heights), n = std::ssize(heights[0]);
        std::vector<std::vector<bool>> pac(m, std::vector<bool>(n));
        std::vector<std::vector<bool>> atl(m, std::vector<bool>(n));
        std::deque<std::vector<int>> pq;
        std::deque<std::vector<int>> aq;
        for (int r = 0; r < m; ++r) {
            mark(pac, pq, r, 0);
            mark(atl, aq, r, n - 1);
        }
        for (int c = 0; c < n; ++c) {
            mark(pac, pq, 0, c);
            mark(atl, aq, m - 1, c);
        }
        bfs(heights, pac, pq);
        bfs(heights, atl, aq);
        std::vector<std::vector<int>> out;
        for (int r = 0; r < m; ++r) {
            for (int c = 0; c < n; ++c) {
                if (pac[r][c] && atl[r][c]) out.push_back({r, c});
            }
        }
        return out;
    }

private:
    static void mark(std::vector<std::vector<bool>>& seen, std::deque<std::vector<int>>& q, int r, int c) {
        if (!seen[r][c]) {
            seen[r][c] = true;
            q.push_back({r, c});
        }
    }

    static void bfs(const std::vector<std::vector<int>>& h, std::vector<std::vector<bool>>& seen,
                    std::deque<std::vector<int>>& q) {
        std::vector<std::vector<int>> dirs = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
        while (!q.empty()) {
            std::vector<int> cell = std::move(q.front());
            q.pop_front();
            for (const std::vector<int>& d : dirs) {
                int r = cell[0] + d[0], c = cell[1] + d[1];
                if (r >= 0 && r < std::ssize(h) && c >= 0 && c < std::ssize(h[0]) && !seen[r][c] &&
                    h[r][c] >= h[cell[0]][cell[1]]) {
                    mark(seen, q, r, c);
                }
            }
        }
    }
};
""",
            trace=r"""
function run(h) {
  const m = h.length, n = h[0].length;
  const climb = starts => { const seen = new Set(starts.map(([r, c]) => `${r},${c}`)), q = starts.slice(); while (q.length) { const [r, c] = q.shift(); for (const [dr, dc] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const a = r + dr, b = c + dc, k = `${a},${b}`; if (a >= 0 && a < m && b >= 0 && b < n && !seen.has(k) && h[a][b] >= h[r][c]) { seen.add(k); q.push([a, b]); } } } return seen; };
  const pS = [], aS = []; for (let r = 0; r < m; r++) { pS.push([r, 0]); aS.push([r, n - 1]); } for (let c = 0; c < n; c++) { pS.push([0, c]); aS.push([m - 1, c]); }
  const pac = climb(pS);
  A.step('Pacific (top and left edges): climb uphill from the border. Every blue cell can drain into the Pacific.', A.grid('heights', h, { hl: [...pac].map(k => [k, 'sel']) }));
  const atl = climb(aS);
  A.step('Atlantic (bottom and right edges): the same from the other border. Purple cells drain into the Atlantic.', A.grid('heights', h, { hl: [...atl].map(k => [k, 'alt']) }));
  const both = [...pac].filter(k => atl.has(k));
  A.step(`${both.length} cells drain into both oceans (green).`, A.grid('heights', h, { hl: both.map(k => [k, 'ok']) }), A.text('Result', both.map(k => `[${k}]`).join(' '), 'ok'));
}
A.scenario('Classic', '5 × 5 heights', () => run([[1, 2, 2, 3, 5], [3, 2, 3, 4, 4], [2, 4, 5, 3, 1], [6, 7, 1, 4, 5], [5, 1, 1, 2, 4]]));
""",
        ),
    ],
)
