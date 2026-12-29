"""1020. Number of Enclaves"""

PROBLEM = dict(
    num=1020,
    slug='number-of-enclaves',
    title='Number of Enclaves',
    diff='Medium',
    topic='Graph DFS',
    spec=r"""
In a grid of `0` (sea) and `1` (land), a move goes to a 4-adjacent land cell or off the grid edge. Return the number of land cells from
which you **cannot** walk off the grid.

**Example**
```
0 0 0 0
1 0 1 0
0 1 1 0      → 3
0 0 0 0
```

**Constraints**
* `1 <= m, n <= 500`
""",
    test=r"""
static NumberOfEnclaves solution;

TEST(examples) {
    expectEqual(3, solution.numEnclaves({{0, 0, 0, 0}, {1, 0, 1, 0}, {0, 1, 1, 0}, {0, 0, 0, 0}}));
    expectEqual(0, solution.numEnclaves({{0, 1, 1, 0}, {0, 0, 1, 0}, {0, 0, 1, 0}, {0, 0, 0, 0}}));
    expectEqual(0, solution.numEnclaves({{1}}));
    expectEqual(1, solution.numEnclaves({{0, 0, 0}, {0, 1, 0}, {0, 0, 0}}));
}
""",
    versions=[
        dict(
            name='Flood fill from the border',
            idea='Sink every land cell reachable from the border; whatever land is left cannot walk off the grid.',
            approach=r"""
**Reverse the question.** A land cell can escape iff it is connected to a border land cell. Flood fill (iteratively, with a stack) from
every border land cell, marking cells as visited. Count the land cells that were never reached.

* Time: **O(mn)** — each cell is sunk or counted at most once.
* Space: **O(mn)** — the visited marks and stack.
""",
            code=r"""
class NumberOfEnclaves {
public:
    int numEnclaves(const std::vector<std::vector<int>>& grid) {
        int m = std::ssize(grid), n = std::ssize(grid[0]);
        std::vector<std::vector<bool>> seen(m, std::vector<bool>(n));
        std::stack<std::vector<int>> stack;
        for (int r = 0; r < m; ++r)
            for (int c = 0; c < n; ++c)
                if ((r == 0 || c == 0 || r == m - 1 || c == n - 1) && grid[r][c] == 1) {
                    seen[r][c] = true;
                    stack.push({r, c});
                }
        std::vector<std::vector<int>> dirs = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
        while (!stack.empty()) {
            std::vector<int> p = std::move(stack.top());
            stack.pop();
            for (const std::vector<int>& d : dirs) {
                int r = p[0] + d[0], c = p[1] + d[1];
                if (r >= 0 && c >= 0 && r < m && c < n && grid[r][c] == 1 && !seen[r][c]) {
                    seen[r][c] = true;
                    stack.push({r, c});
                }
            }
        }
        int count = 0;
        for (int r = 0; r < m; ++r)
            for (int c = 0; c < n; ++c)
                if (grid[r][c] == 1 && !seen[r][c]) ++count;
        return count;
    }
};
""",
            trace=r"""
function run(g) {
  const m = g.length, n = g[0].length, seen = new Set(), hl = {}, st = [];
  for (let r = 0; r < m; r++) for (let c = 0; c < n; c++) if ((r === 0 || c === 0 || r === m - 1 || c === n - 1) && g[r][c] === 1) { seen.add(`${r},${c}`); st.push([r, c]); hl[`${r},${c}`] = 'bad'; }
  A.step(`Land on the border can walk off directly: ${st.length} cell${st.length === 1 ? '' : 's'} (red).`, A.grid('grid', g, { hl }));
  while (st.length) {
    const [r, c] = st.pop(), added = [];
    [[1, 0], [-1, 0], [0, 1], [0, -1]].forEach(([dr, dc]) => { const a = r + dr, b = c + dc, k = `${a},${b}`; if (a >= 0 && b >= 0 && a < m && b < n && g[a][b] === 1 && !seen.has(k)) { seen.add(k); st.push([a, b]); hl[k] = 'bad'; added.push(k); } });
    if (added.length) A.step(`From (${r},${c}) the walk reaches ${added.map(k => `(${k})`).join(', ')}: they can escape too.`, A.grid('grid', g, { hl }));
  }
  let count = 0;
  for (let r = 0; r < m; r++) for (let c = 0; c < n; c++) if (g[r][c] === 1 && !seen.has(`${r},${c}`)) { count++; hl[`${r},${c}`] = 'ok'; }
  A.step(`Land never reached from the border (green) is trapped: ${count} cell${count === 1 ? '' : 's'}.`, A.grid('grid', g, { hl }));
  A.step(`Enclaves: ${count}.`, A.text('Result', count, 'ok'));
}
A.scenario('Example', '4 × 4', () => run([[0, 0, 0, 0], [1, 0, 1, 0], [0, 1, 1, 0], [0, 0, 0, 0]]));
A.scenario('All escape', 'touches the edge', () => run([[0, 1, 1, 0], [0, 0, 1, 0], [0, 0, 1, 0], [0, 0, 0, 0]]));
""",
        ),
        dict(
            name='Union-find with an outside node',
            idea='Connect land cells with their neighbours and border cells with the outside.',
            approach=r"""
**Groups instead of a search.** One extra node stands for everything beyond the border. After all connections, count the land cells that are not in the group of the outside.

* Time: **O(m · n)** — a constant number of connections per cell, each almost constant.
* Space: **O(m · n)** — the parents.
""",
            code=r"""
class NumberOfEnclaves {
public:
    int numEnclaves(const std::vector<std::vector<int>>& grid) {
        int m = std::ssize(grid), n = std::ssize(grid[0]), outside = m * n, enclosed = 0;
        std::vector<int> parent(m * n + 1);
        for (int i = 0; i <= outside; ++i) parent[i] = i;
        for (int r = 0; r < m; ++r) {
            for (int c = 0; c < n; ++c) {
                if (grid[r][c] == 0) continue;
                int cell = r * n + c;
                if (r == 0 || c == 0 || r == m - 1 || c == n - 1) parent[find(parent, cell)] = find(parent, outside);
                if (r > 0 && grid[r - 1][c] == 1) parent[find(parent, cell)] = find(parent, cell - n);
                if (c > 0 && grid[r][c - 1] == 1) parent[find(parent, cell)] = find(parent, cell - 1);
            }
        }
        for (int i = 0; i < outside; ++i)
            if (grid[i / n][i % n] == 1 && find(parent, i) != find(parent, outside)) ++enclosed;
        return enclosed;
    }

private:
    int find(std::vector<int>& parent, int x) {
        while (parent[x] != x) x = parent[x] = parent[parent[x]];
        return x;
    }
};
""",
            tc='n2',
            sc='n2',
            trace=r"""
function run(G) {
  const m = G.length, n = G[0].length, P = [...Array(m * n + 1).keys()], f = x => { while (P[x] !== x) x = P[x]; return x; }, O = m * n; const V = (h = {}) => A.grid('groups, – is water', G.map((q, r) => q.map((x, c) => (x ? (f(r * n + c) === f(O) ? 'out' : f(r * n + c)) : '–'))), { hl: h }); A.step('Every land cell is its own group.', V()); G.forEach((q, r) => q.forEach((x, c) => { if (!x) return; const i = r * n + c, T = []; if (!r || !c || r === m - 1 || c === n - 1) { P[f(i)] = f(O); T.push('the outside'); } if (r && G[r - 1][c]) { P[f(i)] = f(i - n); T.push('the cell above'); } if (c && G[r][c - 1]) { P[f(i)] = f(i - 1); T.push('the cell on the left'); } A.step(`(${r}, ${c}): ${T.length ? `connect with ${T.join(' and ')}` : 'nothing to connect yet'}.`, V({ [`${r},${c}`]: 'cur' })); })); const E = {}; G.forEach((q, r) => q.forEach((x, c) => { if (x && f(r * n + c) !== f(O)) E[`${r},${c}`] = 'ok'; })); const k = Object.keys(E).length; A.step(`${k} land cell${k === 1 ? ' is' : 's are'} not connected with the outside.`, V(E), A.text('Result', k, 'ok'));
}
A.scenario('Three enclosed cells', '4 × 4 grid', () => run([[0, 0, 0, 0], [1, 0, 1, 0], [0, 1, 1, 0], [0, 0, 0, 0]]));
A.scenario('Way to the border', '4 × 4 grid', () => run([[0, 1, 1, 0], [0, 0, 1, 0], [0, 0, 1, 0], [0, 0, 0, 0]]));
""",
        ),
    ],
)
