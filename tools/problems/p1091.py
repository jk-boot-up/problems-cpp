"""1091. Shortest Path in Binary Matrix"""

PROBLEM = dict(
    num=1091,
    slug='shortest-path-in-binary-matrix',
    title='Shortest Path in Binary Matrix',
    diff='Medium',
    topic='Graph BFS',
    spec=r"""
In an `n × n` grid of `0` (open) and `1` (blocked), return the number of cells on the shortest path from the top-left to the
bottom-right moving in any of the 8 directions through open cells, or `-1`.

**Example**
```
[[0,1],[1,0]]                 → 2
[[0,0,0],[1,1,0],[1,1,0]]     → 4
[[1,0,0],[1,1,0],[1,1,0]]     → -1
```

**Constraints**
* `1 <= n <= 100`
""",
    test=r"""
static ShortestPathBinaryMatrix solution;

TEST(examples) {
    expectEqual(2, solution.shortestPathBinaryMatrix({{0, 1}, {1, 0}}));
    expectEqual(4, solution.shortestPathBinaryMatrix({{0, 0, 0}, {1, 1, 0}, {1, 1, 0}}));
    expectEqual(-1, solution.shortestPathBinaryMatrix({{1, 0, 0}, {1, 1, 0}, {1, 1, 0}}));
    expectEqual(1, solution.shortestPathBinaryMatrix({{0}}));
    expectEqual(-1, solution.shortestPathBinaryMatrix({{0, 1}, {1, 1}}));
}
""",
    versions=[
        dict(
            name='8-direction BFS',
            idea='BFS over the 8-connected open cells from the top-left; the first time it reaches the bottom-right is the shortest path.',
            approach=r"""
**BFS.** Every move costs the same, so breadth-first search finds the shortest path. Start from `(0,0)` with length 1 (if it is open), mark
cells when they are queued, and explore all 8 neighbours. The length when `(n-1, n-1)` is dequeued is the answer.

* Time: **O(n²)** — each cell once, 8 neighbours.
* Space: **O(n²)** — the queue and marks.
""",
            code=r"""
class ShortestPathBinaryMatrix {
public:
    int shortestPathBinaryMatrix(const std::vector<std::vector<int>>& grid) {
        int n = std::ssize(grid);
        if (grid[0][0] == 1 || grid[n - 1][n - 1] == 1) return -1;
        std::vector<std::vector<int>> dist(n, std::vector<int>(n));
        dist[0][0] = 1;
        std::queue<std::vector<int>> queue;
        queue.push({0, 0});
        while (!queue.empty()) {
            std::vector<int> p = std::move(queue.front());
            queue.pop();
            if (p[0] == n - 1 && p[1] == n - 1) return dist[p[0]][p[1]];
            for (int dr = -1; dr <= 1; ++dr)
                for (int dc = -1; dc <= 1; ++dc) {
                    int r = p[0] + dr, c = p[1] + dc;
                    if (r < 0 || c < 0 || r >= n || c >= n || grid[r][c] == 1 || dist[r][c] != 0) continue;
                    dist[r][c] = dist[p[0]][p[1]] + 1;
                    queue.push({r, c});
                }
        }
        return -1;
    }
};
""",
            trace=r"""
function run(g) {
  const n = g.length, dist = g.map(r => r.map(v => (v ? '■' : ''))), q = [[0, 0]];
  if (g[0][0] || g[n - 1][n - 1]) { A.step('A corner is blocked: no path.', A.grid('grid', g), A.text('Result', -1, 'bad')); return; }
  dist[0][0] = 1;
  A.step('BFS from the top-left. Each cell shows the path length when it is first reached (8 directions allowed).', A.grid('distance', dist, { hl: { '0,0': 'cur' } }));
  let level = 1;
  while (q.length) {
    const next = [];
    for (const [r, c] of q) for (let dr = -1; dr <= 1; dr++) for (let dc = -1; dc <= 1; dc++) { const a = r + dr, b = c + dc; if (a < 0 || b < 0 || a >= n || b >= n || g[a][b] || dist[a][b] !== '') continue; dist[a][b] = level + 1; next.push([a, b]); }
    if (dist[n - 1][n - 1] !== '' && typeof dist[n - 1][n - 1] === 'number') { A.step(`The bottom-right is reached with length ${dist[n - 1][n - 1]}.`, A.grid('distance', dist, { hl: { [`${n - 1},${n - 1}`]: 'ok' } }), A.text('Result', dist[n - 1][n - 1], 'ok')); return; }
    if (!next.length) break;
    level++;
    A.step(`Length ${level}: ${next.length} new cell${next.length === 1 ? '' : 's'}.`, A.grid('distance', dist, { hl: Object.fromEntries(next.map(([a, b]) => [`${a},${b}`, 'cur'])) }));
    q.length = 0; q.push(...next);
  }
  A.step('The search ran out of cells.', A.text('Result', -1, 'bad'));
}
A.scenario('Detour', '3 × 3', () => run([[0, 0, 0], [1, 1, 0], [1, 1, 0]]));
A.scenario('Diagonal', '4 × 4', () => run([[0, 0, 1, 0], [1, 0, 1, 0], [1, 1, 0, 1], [0, 0, 0, 0]]));
""",
        ),
        dict(
            name='Prefer cells near the goal',
            idea='A* search visits first where the shortest total way is still possible.',
            approach=r"""
**Estimate the rest.** From `(r, c)`, at least `max(n-1-r, n-1-c)` more steps are needed. The heap is ordered by the length so far plus this estimate. Since the estimate is never too large, the first arrival at the goal is optimal. In open areas, far fewer cells are visited than with a plain search.

* Time: **O(n² log n)** — each cell can enter the heap; often much less.
* Space: **O(n²)** — distances and heap.
""",
            code=r"""
class ShortestPathBinaryMatrix {
public:
    int shortestPathBinaryMatrix(const std::vector<std::vector<int>>& grid) {
        int n = std::ssize(grid);
        if (grid[0][0] == 1 || grid[n - 1][n - 1] == 1) return -1;
        std::vector<std::vector<int>> length(n, std::vector<int>(n));
        length[0][0] = 1;
        auto heapOrder = [](const std::vector<int>& a, const std::vector<int>& b) { return a[0] > b[0]; };
        std::priority_queue<std::vector<int>, std::vector<std::vector<int>>, decltype(heapOrder)> heap(heapOrder);
        heap.push({n, 0, 0, 1});
        while (!heap.empty()) {
            std::vector<int> top = heap.top();
            heap.pop();
            int r = top[1], c = top[2], steps = top[3];
            if (r == n - 1 && c == n - 1) return steps;
            if (steps > length[r][c]) continue;
            for (int a = std::max(0, r - 1); a <= std::min(n - 1, r + 1); ++a) {
                for (int b = std::max(0, c - 1); b <= std::min(n - 1, c + 1); ++b) {
                    if (grid[a][b] == 1 || (length[a][b] > 0 && length[a][b] <= steps + 1)) continue;
                    length[a][b] = steps + 1;
                    heap.push({steps + 1 + std::max(n - 1 - a, n - 1 - b), a, b, steps + 1});
                }
            }
        }
        return -1;
    }
};
""",
            tc='nlogn',
            sc='n2',
            trace=r"""
function run(G) {
  const n = G.length, L = G.map(r => r.map(() => '')), Q = [[n, 0, 0, 1]], D = {}; if (G[0][0] || G[n - 1][n - 1]) return; L[0][0] = 1; let v = 0; const V = h => [A.grid('grid', G, { hl: { ...D, ...h } }), A.grid('length', L)]; A.step(`The best possible length is ${n}.`, V({ '0,0': 'cur' })); while (Q.length) { Q.sort((x, y) => x[0] - y[0]); const [e, r, c, s] = Q.shift(); if (r === n - 1 && c === n - 1) { A.step(`The goal is reached with length ${s}.`, V({ [`${r},${c}`]: 'ok' }), A.vars({ visited: v })); A.step(`${s}.`, A.text('Result', s, 'ok')); return; } if (s > L[r][c]) continue; v++; const N = []; for (let a = Math.max(0, r - 1); a <= Math.min(n - 1, r + 1); a++) for (let b = Math.max(0, c - 1); b <= Math.min(n - 1, c + 1); b++) { if (G[a][b] || (L[a][b] !== '' && L[a][b] <= s + 1)) continue; L[a][b] = s + 1; Q.push([s + 1 + Math.max(n - 1 - a, n - 1 - b), a, b, s + 1]); N.push(`${a},${b}`); } D[`${r},${c}`] = 'sel'; A.step(`Visit (${r}, ${c}) with length ${s}, total at least ${e}: ${N.length} new neighbour${N.length === 1 ? '' : 's'}.`, V({ ...Object.fromEntries(N.map(k => [k, 'alt'])), [`${r},${c}`]: 'cur' }), A.vars({ visited: v })); } A.step('The heap is empty: no way.', A.text('Result', -1, 'bad'));
}
A.scenario('Open area', '4 × 4, one blocked cell', () => run([[0, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 0], [0, 0, 0, 0]]));
A.scenario('Detour', '4 × 4 with a wall', () => run([[0, 0, 1, 0], [1, 0, 1, 0], [1, 1, 0, 1], [0, 0, 0, 0]]));
A.scenario('No way', '3 × 3', () => run([[0, 1, 0], [1, 1, 0], [0, 0, 0]]));
""",
        ),
    ],
)
