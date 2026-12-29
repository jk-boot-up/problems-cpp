"""200. Number of Islands"""

PROBLEM = dict(
    num=200,
    slug='number-of-islands',
    title='Number of Islands',
    diff='Medium',
    topic='Graph General',
    spec=r"""
Given an `m × n` grid of `'1'` (land) and `'0'` (water), count the **islands**. An island is a group of land cells connected
horizontally or vertically; the grid is surrounded by water.

**Example 1**
```
Input:
11110
11010
11000
00000
Output: 1
```

**Example 2**
```
Input:
11000
11000
00100
00011
Output: 3
```

**Constraints**
* `1 <= m, n <= 300`
""",
    test=r"""
static NumberOfIslands solution;

static std::vector<std::string> grid(const std::vector<std::string>& rows) { return rows; }

TEST(oneIsland) { expectEqual(1, solution.numIslands(grid({"11110", "11010", "11000", "00000"}))); }

TEST(threeIslands) { expectEqual(3, solution.numIslands(grid({"11000", "11000", "00100", "00011"}))); }

TEST(noLand) { expectEqual(0, solution.numIslands(grid({"000"}))); }
""",
    versions=[
        dict(
            name='BFS flood fill',
            idea='Same scan, but explore each island breadth-first with a queue.',
            approach=r"""
**Queue instead of stack.** Each new land cell is enqueued and marked; neighbours are explored level by level.

* Time: **O(m·n)** — each cell is processed once.
* Space: **O(min(m, n))** — the BFS frontier of a grid stays roughly as wide as its smaller side.
""",
            code=r"""
class NumberOfIslands {
public:
    int numIslands(std::vector<std::string> grid) {
        int m = std::ssize(grid), n = std::ssize(grid[0]), islands = 0;
        std::vector<std::vector<int>> dirs = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
        for (int r = 0; r < m; ++r) {
            for (int c = 0; c < n; ++c) {
                if (grid[r][c] != '1') continue;
                ++islands;
                std::queue<std::vector<int>> queue;
                queue.push({r, c});
                grid[r][c] = '0';
                while (!queue.empty()) {
                    std::vector<int> cell = std::move(queue.front());
                    queue.pop();
                    for (const std::vector<int>& d : dirs) {
                        int nr = cell[0] + d[0], nc = cell[1] + d[1];
                        if (nr >= 0 && nr < m && nc >= 0 && nc < n && grid[nr][nc] == '1') {
                            grid[nr][nc] = '0';
                            queue.push({nr, nc});
                        }
                    }
                }
            }
        }
        return islands;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(rows) {
  const g = rows.map(r => [...r]), m = g.length, n = g[0].length, color = {};
  let count = 0;
  for (let r = 0; r < m; r++) for (let c = 0; c < n; c++) {
    if (g[r][c] !== '1') continue;
    count++; let q = [[r, c]]; g[r][c] = '0'; let wave = 0;
    while (q.length) {
      q.forEach(([x, y]) => (color[`${x},${y}`] = wave ? 'sel' : 'cur'));
      A.step(`Island #${count}, BFS wave ${wave}: ${q.length} cell${q.length > 1 ? 's' : ''}.`, A.grid('grid', g.map(rw => rw.map(() => '')), { hl: Object.entries(color).concat(rows.flatMap((rw, i) => [...rw].map((ch, j) => (ch === '1' && !color[`${i},${j}`] ? [`${i},${j}`, 'bar'] : null)).filter(Boolean))) }), A.vars({ islands: count }));
      q.forEach(([x, y]) => (color[`${x},${y}`] = 'ok'));
      const nq = [];
      for (const [x, y] of q) for (const [dx, dy] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const a = x + dx, b = y + dy; if (a >= 0 && a < m && b >= 0 && b < n && g[a][b] === '1') { g[a][b] = '0'; nq.push([a, b]); } }
      q = nq; wave++;
    }
  }
  A.step(`${count} islands.`, A.text('Result', count, 'ok'));
}
A.scenario('One big island', 'the first example', () => run(['11110', '11010', '11000', '00000']));
""",
        ),
        dict(
            name='DFS flood fill',
            idea='Scan the grid; each unvisited land cell starts a new island, which a flood fill sinks completely.',
            approach=r"""
**Flood fill.** For each `'1'`, count one island and run DFS to turn the whole connected region into `'0'`, so it is never counted
again. (Iterative DFS with an explicit stack avoids deep recursion on large islands.)

* Time: **O(m·n)** — each cell is visited a constant number of times.
* Space: **O(m·n)** — the stack in the worst case (one giant island).
""",
            code=r"""
class NumberOfIslands {
public:
    int numIslands(std::vector<std::string> grid) {
        int m = std::ssize(grid), n = std::ssize(grid[0]), islands = 0;
        std::vector<std::vector<int>> dirs = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
        for (int r = 0; r < m; ++r) {
            for (int c = 0; c < n; ++c) {
                if (grid[r][c] != '1') continue;
                ++islands;
                std::stack<std::vector<int>> stack;
                stack.push({r, c});
                grid[r][c] = '0';
                while (!stack.empty()) {
                    std::vector<int> cell = std::move(stack.top());
                    stack.pop();
                    for (const std::vector<int>& d : dirs) {
                        int nr = cell[0] + d[0], nc = cell[1] + d[1];
                        if (nr >= 0 && nr < m && nc >= 0 && nc < n && grid[nr][nc] == '1') {
                            grid[nr][nc] = '0';
                            stack.push({nr, nc});
                        }
                    }
                }
            }
        }
        return islands;
    }
};
""",
            trace=r"""
function run(rows) {
  const g = rows.map(r => [...r]), m = g.length, n = g[0].length, color = {};
  const hues = ['ok', 'sel', 'alt', 'cur'];
  const view = () => A.grid('grid', g.map(r => r.map(() => '')), { hl: Object.entries(color).concat(rows.flatMap((r, i) => [...r].map((ch, j) => (ch === '1' && !color[`${i},${j}`] ? [`${i},${j}`, 'bar'] : null)).filter(Boolean))) });
  let count = 0;
  A.step('Grey cells are unvisited land. Scan the grid; each new land cell starts an island, and a flood fill colours all of it.', view(), A.vars({ islands: 0 }));
  for (let r = 0; r < m; r++) for (let c = 0; c < n; c++) {
    if (g[r][c] !== '1') continue;
    count++; const hue = hues[(count - 1) % hues.length];
    const st = [[r, c]]; g[r][c] = '0'; color[`${r},${c}`] = hue; let size = 1;
    while (st.length) { const [x, y] = st.pop(); for (const [dx, dy] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const a = x + dx, b = y + dy; if (a >= 0 && a < m && b >= 0 && b < n && g[a][b] === '1') { g[a][b] = '0'; color[`${a},${b}`] = hue; st.push([a, b]); size++; } } }
    A.step(`Land at (${r},${c}) is new: island #${count}. The flood fill marks all ${size} of its cells as visited.`, view(), A.vars({ islands: count }));
  }
  A.step(`The scan is complete. There ${count === 1 ? 'is 1 island' : `are ${count} islands`}.`, view(), A.text('Result', count, 'ok'));
}
A.scenario('Three islands', 'the second example', () => run(['11000', '11000', '00100', '00011']));
A.scenario('One big island', 'the first example', () => run(['11110', '11010', '11000', '00000']));
""",
        ),
    ],
)
