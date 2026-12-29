"""2812. Find the Safest Path in a Grid"""

PROBLEM = dict(
    num=2812,
    slug='find-the-safest-path-in-a-grid',
    title='Find the Safest Path in a Grid',
    diff='Medium',
    topic='Shortest Path',
    spec=r"""
In an `n x n` grid, 1 marks a thief. The safeness of a path from the top-left to the bottom-right is the smallest Manhattan distance from any of its cells to any thief. Return the largest possible safeness.

**Example**
```
[[1,0,0],[0,0,0],[0,0,1]]                     → 0
[[0,0,1],[0,0,0],[0,0,0]]                     → 2
[[0,0,0,1],[0,0,0,0],[0,0,0,0],[1,0,0,0]]     → 2
```

**Constraints**
* `1 <= n <= 400`, at least one thief
""",
    test=r"""
static SafestPathInGrid solution;

TEST(examples) {
    expectEqual(0, solution.maximumSafenessFactor({{1, 0, 0}, {0, 0, 0}, {0, 0, 1}}));
    expectEqual(2, solution.maximumSafenessFactor({{0, 0, 1}, {0, 0, 0}, {0, 0, 0}}));
    expectEqual(2, solution.maximumSafenessFactor({{0, 0, 0, 1}, {0, 0, 0, 0}, {0, 0, 0, 0}, {1, 0, 0, 0}}));
    expectEqual(0, solution.maximumSafenessFactor({{1}}));
}
""",
    versions=[
        dict(
            name='Lower the limit step by step',
            idea='Demand a safeness, search for a path, and accept the first demand that works.',
            approach=r"""
**Try each limit.** With all distances known, start with the largest possible value and look for a path that uses only cells of at least this distance. If there is none, lower the limit by one.

* Time: **O(n³)** — up to 2n limits with a search of O(n²).
* Space: **O(n²)** — distances and visited marks.
""",
            code=r"""
class SafestPathInGrid {
    std::vector<std::vector<int>> far;

public:
    int maximumSafenessFactor(const std::vector<std::vector<int>>& grid) {
        int n = std::ssize(grid);
        far = std::vector<std::vector<int>>(n, std::vector<int>(n));
        for (int r = 0; r < n; ++r)
            for (int c = 0; c < n; ++c) far[r][c] = grid[r][c] == 1 ? 0 : 2 * n;
        for (int r = 0; r < n; ++r)
            for (int c = 0; c < n; ++c) {
                // distances from above and left, then from below and right
                if (r > 0) far[r][c] = std::min(far[r][c], far[r - 1][c] + 1);
                if (c > 0) far[r][c] = std::min(far[r][c], far[r][c - 1] + 1);
            }
        for (int r = n - 1; r >= 0; --r)
            for (int c = n - 1; c >= 0; --c) {
                if (r < n - 1) far[r][c] = std::min(far[r][c], far[r + 1][c] + 1);
                if (c < n - 1) far[r][c] = std::min(far[r][c], far[r][c + 1] + 1);
            }
        int limit = std::min(far[0][0], far[n - 1][n - 1]);
        while (!reaches(limit)) --limit;
        return limit;
    }

private:
    bool reaches(int limit) {
        int n = std::ssize(far);
        std::vector<std::vector<bool>> seen(n, std::vector<bool>(n));
        std::stack<std::vector<int>> stack;
        stack.push({0, 0});
        while (!stack.empty()) {
            std::vector<int> q = std::move(stack.top());
            stack.pop();
            int r = q[0], c = q[1];
            if (r < 0 || c < 0 || r == n || c == n || seen[r][c] || far[r][c] < limit) continue;
            if (r == n - 1 && c == n - 1) return true;
            seen[r][c] = true;
            stack.push({r - 1, c});
            stack.push({r, c - 1});
            stack.push({r + 1, c});
            stack.push({r, c + 1});
        }
        return false;
    }
};
""",
            tc='n3',
            sc='n2',
            trace=r"""
function run(g) {
  const n = g.length, T = []; g.forEach((r, i) => r.forEach((x, j) => x && T.push([i, j]))); const D = g.map((r, i) => r.map((_, j) => Math.min(...T.map(t => Math.abs(t[0] - i) + Math.abs(t[1] - j))))); A.step('Thieves are marked red.', A.grid('grid', g, { hl: Object.fromEntries(T.map(t => [t, 'bad'])) })); A.step('Compute all distances first.', A.grid('distance to a thief', D)); for (let L = Math.min(D[0][0], D[n - 1][n - 1]); ; L--) { const s = { '0,0': 'ok' }, q = [[0, 0]]; while (q.length) { const [r, c] = q.pop(); for (const [a, b] of [[r, c + 1], [r + 1, c], [r, c - 1], [r - 1, c]]) if (D[a]?.[b] >= L && !s[`${a},${b}`]) { s[`${a},${b}`] = 'ok'; q.push([a, b]); } } const ok = s[`${n - 1},${n - 1}`]; A.step(`Only cells with distance at least ${L}: the goal ${ok ? 'is reached' : 'is cut off'}.`, A.grid('distance to a thief', D, { hl: { ...Object.fromEntries(D.flatMap((r, i) => r.flatMap((x, j) => (x < L ? [[`${i},${j}`, 'bad']] : [])))), ...s } })); if (ok) { A.step(`Largest safeness: ${L}.`, A.text('Result', L, 'ok')); return; } }
}
A.scenario('A thief in the middle', '4 × 4', () => run([[0, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 0], [0, 0, 0, 0]]));
A.scenario('A wall of thieves', '4 × 4', () => run([[0, 0, 0, 0], [0, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 0]]));
""",
        ),
        dict(
            name='Distance map and widest path',
            idea="First find each cell's distance to a thief, then always walk on through the safest cell available.",
            approach=r"""
**Two searches.** A BFS from all thieves together gives the distance of every cell. Then a max-heap version of Dijkstra maximizes the smallest value on the way: take the cell with the best safeness so far, and give each neighbour the minimum of that and its own distance.

* Time: **O(n² log n)** — the BFS is O(n²), the heap adds the logarithm.
* Space: **O(n²)** — distances and heap.
""",
            code=r"""
class SafestPathInGrid {
public:
    int maximumSafenessFactor(const std::vector<std::vector<int>>& grid) {
        int n = std::ssize(grid);
        std::vector<int> d = {0, 1, 0, -1, 0};
        std::vector<std::vector<int>> far(n, std::vector<int>(n));
        std::queue<std::vector<int>> queue;
        for (int r = 0; r < n; ++r) {
            for (int c = 0; c < n; ++c) {
                far[r][c] = grid[r][c] == 1 ? 0 : -1;
                if (far[r][c] == 0) queue.push({r, c});
            }
        }
        while (!queue.empty()) {
            std::vector<int> q = std::move(queue.front());
            queue.pop();
            for (int i = 0; i < 4; ++i) {
                int r = q[0] + d[i], c = q[1] + d[i + 1];
                if (r < 0 || c < 0 || r == n || c == n || far[r][c] >= 0) continue;
                far[r][c] = far[q[0]][q[1]] + 1;
                queue.push({r, c});
            }
        }
        auto heapOrder = [](const std::vector<int>& a, const std::vector<int>& b) { return b[2] > a[2]; };
        std::priority_queue<std::vector<int>, std::vector<std::vector<int>>, decltype(heapOrder)> heap(heapOrder);
        std::vector<std::vector<bool>> seen(n, std::vector<bool>(n));
        heap.push({0, 0, far[0][0]});
        seen[0][0] = true;
        while (true) {
            std::vector<int> q = heap.top();
            heap.pop();
            if (q[0] == n - 1 && q[1] == n - 1) return q[2];
            for (int i = 0; i < 4; ++i) {
                int r = q[0] + d[i], c = q[1] + d[i + 1];
                if (r < 0 || c < 0 || r == n || c == n || seen[r][c]) continue;
                seen[r][c] = true;
                heap.push({r, c, std::min(q[2], far[r][c])});
            }
        }
    }
};
""",
            trace=r"""
function run(g) {
  const n = g.length, T = [], D = g.map((r, i) => r.map((x, j) => { if (x) T.push([i, j]); return 0; })); D.forEach((r, i) => r.forEach((_, j) => (D[i][j] = Math.min(...T.map(t => Math.abs(t[0] - i) + Math.abs(t[1] - j)))))); A.step('1 marks a thief.', A.grid('grid', g, { hl: Object.fromEntries(T.map(t => [t, 'bad'])) })); A.step('A search from all thieves at once gives every cell its distance.', A.grid('distance to a thief', D, { hl: Object.fromEntries(T.map(t => [t, 'bad'])) })); const S = { '0,0': 1 }, done = {}; let h = [[0, 0, D[0][0]]]; for (; ;) { h.sort((a, b) => b[2] - a[2]); const [r, c, s] = h.shift(); done[`${r},${c}`] = 'sel'; const end = r === n - 1 && c === n - 1; A.step(end ? `The goal is taken from the heap with safeness ${s}.` : `Safest open cell: (${r}, ${c}) with ${s}.`, A.grid('distance to a thief', D, { hl: { ...Object.fromEntries(h.map(q => [`${q[0]},${q[1]}`, 'alt'])), ...done, [`${r},${c}`]: end ? 'ok' : 'cur' } }), A.vars({ safeness: s })); if (end) { A.step(`Largest safeness: ${s}.`, A.text('Result', s, 'ok')); return; } for (const [a, b] of [[r, c + 1], [r + 1, c], [r, c - 1], [r - 1, c]]) if (D[a]?.[b] !== undefined && !S[`${a},${b}`]) { S[`${a},${b}`] = 1; h.push([a, b, Math.min(s, D[a][b])]); } }
}
A.scenario('Thief in a corner', '3 × 3', () => run([[0, 0, 1], [0, 0, 0], [0, 0, 0]]));
A.scenario('Between two thieves', '4 × 4', () => run([[0, 0, 0, 1], [0, 0, 0, 0], [0, 0, 0, 0], [1, 0, 0, 0]]));
""",
        ),
    ],
)
