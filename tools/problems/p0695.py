"""695. Max Area of Island"""

PROBLEM = dict(
    num=695,
    slug='max-area-of-island',
    title='Max Area of Island',
    diff='Medium',
    topic='Graph General',
    spec=r"""
In a binary grid, an island is a group of `1`s connected 4-directionally. Return the area of the largest island (0 if none).

**Example**
```
A grid with islands of sizes 1, 3, 4 and 6 → 6
```

**Constraints**
* `1 <= m, n <= 50`
""",
    test=r"""
static MaxAreaOfIsland solution;

TEST(examples) {
    std::vector<std::vector<int>> g = {{0, 0, 1, 0, 0}, {0, 1, 1, 0, 1}, {0, 0, 0, 1, 1}, {1, 1, 0, 1, 1}};
    expectEqual(5, solution.maxAreaOfIsland(g));
    expectEqual(0, solution.maxAreaOfIsland(lvalue(std::vector<std::vector<int>>{{0, 0, 0}})));
}
""",
    versions=[
        dict(
            name='Breadth-first search',
            idea='Visit each island in rings with a queue and count its cells.',
            approach=r"""
**Queue instead of recursion.** Each unvisited land cell starts a search. Cells are marked when they enter the queue, so none is counted twice. Large islands cannot overflow the call stack.

* Time: **O(m · n)** — each cell enters the queue at most once.
* Space: **O(m · n)** — marks and queue.
""",
            code=r"""
class MaxAreaOfIsland {
public:
    int maxAreaOfIsland(const std::vector<std::vector<int>>& grid) {
        int m = std::ssize(grid), n = std::ssize(grid[0]), best = 0;
        std::vector<bool> seen(m * n);
        for (int start = 0; start < m * n; ++start) {
            if (grid[start / n][start % n] == 0 || seen[start]) continue;
            seen[start] = true;
            std::queue<int> queue;
            queue.push(start);
            int area = 0;
            while (!queue.empty()) {
                int cell = queue.front();
                queue.pop();
                ++area;
                for (const std::vector<int>& d : std::vector<std::vector<int>>{{-1, 0}, {1, 0}, {0, -1}, {0, 1}}) {
                    int r = cell / n + d[0], c = cell % n + d[1];
                    if (r < 0 || c < 0 || r == m || c == n || grid[r][c] == 0 || seen[r * n + c]) continue;
                    seen[r * n + c] = true;
                    queue.push(r * n + c);
                }
            }
            best = std::max(best, area);
        }
        return best;
    }
};
""",
            tc='n2',
            sc='n',
            test=r"""
static MaxAreaOfIsland solution;

TEST(examples) {
    std::vector<std::vector<int>> g = {{0, 0, 1, 0, 0}, {0, 1, 1, 0, 1}, {0, 0, 0, 1, 1}, {1, 1, 0, 1, 1}};
    expectEqual(5, solution.maxAreaOfIsland(g));
    expectEqual(0, solution.maxAreaOfIsland({{0, 0, 0}}));
}
""",
            trace=r"""
function run(G) {
  const S = {}; let b = 0; A.step('Search an unvisited land cell.', A.grid('grid', G)); G.forEach((q, i) => q.forEach((x, j) => { if (!x || S[`${i},${j}`]) return; const Q = [[i, j]]; S[`${i},${j}`] = 'sel'; let a = 0; A.step(`A new island begins at (${i}, ${j}).`, A.grid('grid', G, { hl: { ...S, [`${i},${j}`]: 'cur' } }), A.vars({ area: a, best: b })); while (Q.length) { const [r, c] = Q.shift(); a++; for (const [u, v] of [[r - 1, c], [r + 1, c], [r, c - 1], [r, c + 1]]) if (G[u]?.[v] && !S[`${u},${v}`]) { S[`${u},${v}`] = 'sel'; Q.push([u, v]); } A.step(`Count (${r}, ${c}): area ${a}.`, A.grid('grid', G, { hl: { ...S, [`${r},${c}`]: 'cur' } }), A.arr('queue', Q.map(p => `(${p})`), { noIdx: true }), A.vars({ area: a, best: b })); } b = Math.max(b, a); })); A.step(`Largest area ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Several islands', '4 × 5 grid', () => run([[0, 0, 1, 0, 0], [0, 1, 1, 0, 1], [0, 0, 0, 1, 1], [1, 1, 0, 1, 1]]));
""",
        ),
        dict(
            name='DFS flood fill',
            idea='Flood-fill each island once, counting its cells, and keep the largest count.',
            approach=r"""
**Flood fill.** For each unvisited `1`, run DFS with an explicit stack, zeroing cells as they are counted.

* Time: **O(m·n)** — each cell is visited once.
* Space: **O(m·n)** — the stack in the worst case.
""",
            code=r"""
class MaxAreaOfIsland {
public:
    int maxAreaOfIsland(std::vector<std::vector<int>>& grid) {
        int m = std::ssize(grid), n = std::ssize(grid[0]), best = 0;
        std::vector<std::vector<int>> dirs = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
        for (int r = 0; r < m; ++r) {
            for (int c = 0; c < n; ++c) {
                if (grid[r][c] != 1) continue;
                int area = 0;
                std::stack<std::vector<int>> stack;
                stack.push({r, c});
                grid[r][c] = 0;
                while (!stack.empty()) {
                    std::vector<int> cell = std::move(stack.top());
                    stack.pop();
                    ++area;
                    for (const std::vector<int>& d : dirs) {
                        int a = cell[0] + d[0], b = cell[1] + d[1];
                        if (a >= 0 && a < m && b >= 0 && b < n && grid[a][b] == 1) {
                            grid[a][b] = 0;
                            stack.push({a, b});
                        }
                    }
                }
                best = std::max(best, area);
            }
        }
        return best;
    }
};
""",
            trace=r"""
function run(g0) {
  const g = g0.map(r => r.slice()), m = g.length, n = g[0].length, col = {}; let best = 0, k = 0;
  const hues = ['sel', 'alt', 'cur', 'ok'];
  const view = msg => A.step(msg, A.grid('grid', g0.map(r => r.map(() => '')), { hl: g0.flatMap((r, i) => r.map((v, j) => [`${i},${j}`, col[`${i},${j}`] || (v ? 'bar' : '')])) }), A.vars({ best }));
  view('Grey cells are land. Flood-fill each island and count its cells.');
  for (let r = 0; r < m; r++) for (let c = 0; c < n; c++) {
    if (g[r][c] !== 1) continue;
    const hue = hues[k++ % 4], st = [[r, c]]; g[r][c] = 0; let area = 0;
    while (st.length) { const [x, y] = st.pop(); area++; col[`${x},${y}`] = hue; for (const [dx, dy] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const a = x + dx, b = y + dy; if (a >= 0 && a < m && b >= 0 && b < n && g[a][b] === 1) { g[a][b] = 0; st.push([a, b]); } } }
    best = Math.max(best, area);
    view(`Island starting at (${r},${c}) has area ${area}. Largest so far: ${best}.`);
  }
  A.step(`The largest island has area ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('Several islands', '4 × 5 grid', () => run([[0, 0, 1, 0, 0], [0, 1, 1, 0, 1], [0, 0, 0, 1, 1], [1, 1, 0, 1, 1]]));
""",
        ),
    ],
)
