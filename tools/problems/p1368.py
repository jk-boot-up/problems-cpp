"""1368. Minimum Cost to Make at Least One Valid Path in a Grid"""

PROBLEM = dict(
    num=1368,
    slug='minimum-cost-to-make-at-least-one-valid-path-in-a-grid',
    title='Minimum Cost to Make at Least One Valid Path in a Grid',
    diff='Hard',
    topic='Shortest Path',
    spec=r"""
Each cell has an arrow: 1 right, 2 left, 3 down, 4 up. Changing the arrow of a cell costs 1. Return the smallest cost so that following the arrows from the top-left cell leads to the bottom-right one.

**Example**
```
[[1,1,1,1],[2,2,2,2],[1,1,1,1],[2,2,2,2]] → 3
[[1,1,3],[3,2,2],[1,1,4]]                 → 0
[[1,2],[4,3]]                             → 1
```

**Constraints**
* `1 <= m, n <= 100`
""",
    test=r"""
static MinCostValidPath solution;

TEST(examples) {
    expectEqual(3, solution.minCost({{1, 1, 1, 1}, {2, 2, 2, 2}, {1, 1, 1, 1}, {2, 2, 2, 2}}));
    expectEqual(0, solution.minCost({{1, 1, 3}, {3, 2, 2}, {1, 1, 4}}));
    expectEqual(1, solution.minCost({{1, 2}, {4, 3}}));
    expectEqual(0, solution.minCost({{4}}));
}
""",
    versions=[
        dict(
            name='Dijkstra with a heap',
            idea='Use the general shortest path algorithm.',
            approach=r"""
**Priority queue.** Take the cell with the smallest cost each time. This works for any weights, but every heap operation costs a logarithm.

* Time: **O(m · n · log(m · n))** — heap operations for up to 4 edges per cell.
* Space: **O(m · n)** — costs and heap.
""",
            code=r"""
class MinCostValidPath {
public:
    int minCost(const std::vector<std::vector<int>>& grid) {
        int m = std::ssize(grid), n = std::ssize(grid[0]);
        std::vector<std::vector<int>> move = {{0, 1}, {0, -1}, {1, 0}, {-1, 0}};
        std::vector<std::vector<bool>> done(m, std::vector<bool>(n));
        auto queueOrder = [](const std::vector<int>& a, const std::vector<int>& b) { return a[0] > b[0]; };
        std::priority_queue<std::vector<int>, std::vector<std::vector<int>>, decltype(queueOrder)> queue(queueOrder);
        queue.push({0, 0, 0});
        while (true) {
            std::vector<int> p = queue.top();
            queue.pop();
            int r = p[1], c = p[2];
            if (r == m - 1 && c == n - 1) return p[0];
            if (done[r][c]) continue;
            done[r][c] = true;
            for (int d = 0; d < 4; ++d) {
                int x = r + move[d][0], y = c + move[d][1];
                if (x >= 0 && y >= 0 && x < m && y < n && !done[x][y])
                    queue.push({p[0] + (grid[r][c] == d + 1 ? 0 : 1), x, y});
            }
        }
    }
};
""",
            tc='nlogn',
            sc='n2',
            trace=r"""
function run(G) {
  const m = G.length, n = G[0].length, D = [[0, 1], [0, -1], [1, 0], [-1, 0]], F = {}, AR = G.map(r => r.map(x => ' →←↓↑'[x])), Q = [[0, 0, 0]]; const T = G.map(r => r.map(() => '')); A.step('Always continue with the cheapest cell.', A.grid('arrows', AR)); while (Q.length) { Q.sort((a, b) => a[0] - b[0]); const [k, r, c] = Q.shift(); if (T[r][c] !== '') continue; T[r][c] = k; const e = r === m - 1 && c === n - 1; A.step(`Finish (${r}, ${c}) with cost ${k}.`, A.grid('arrows', AR, { hl: { [`${r},${c}`]: 'cur' } }), A.grid('final cost', T, { hl: { ...F, [`${r},${c}`]: e ? 'ok' : 'cur' } })); F[`${r},${c}`] = 'sel'; if (e) { A.step(`Smallest cost: ${k}.`, A.text('Result', k, 'ok')); return; } D.forEach(([x, y], d) => { const a = r + x, b = c + y; if (a >= 0 && b >= 0 && a < m && b < n && T[a][b] === '') Q.push([k + (G[r][c] === d + 1 ? 0 : 1), a, b]); }); }
}
A.scenario('Two rows against you', '3 × 3', () => run([[1, 1, 1], [2, 2, 2], [1, 1, 1]]));
""",
        ),
        dict(
            name='0-1 breadth-first search',
            idea='Following the arrow is free, any other direction costs 1; free moves go to the front of the queue.',
            approach=r"""
**Weights 0 and 1.** This is a shortest path problem with edges of cost 0 and 1. A deque replaces the heap: neighbours reached for free are added at the front, others at the back, so the cells come out in the order of their cost.

* Time: **O(m · n)** — each cell is finished once, with four edges.
* Space: **O(m · n)** — costs and deque.
""",
            code=r"""
class MinCostValidPath {
public:
    int minCost(const std::vector<std::vector<int>>& grid) {
        int m = std::ssize(grid), n = std::ssize(grid[0]);
        const int move[4][2] = {{0, 1}, {0, -1}, {1, 0}, {-1, 0}};
        std::vector<std::vector<int>> cost(m, std::vector<int>(n, INT_MAX));
        cost[0][0] = 0;
        std::deque<std::pair<int, int>> queue = {{0, 0}};
        while (!queue.empty()) {
            auto [row, col] = queue.front();
            queue.pop_front();
            for (int d = 0; d < 4; ++d) {
                int r = row + move[d][0], c = col + move[d][1];
                if (r < 0 || c < 0 || r == m || c == n) continue;
                int step = grid[row][col] == d + 1 ? 0 : 1, total = cost[row][col] + step;
                if (total >= cost[r][c]) continue;
                cost[r][c] = total;
                if (step == 0) queue.emplace_front(r, c);
                else queue.emplace_back(r, c);
            }
        }
        return cost[m - 1][n - 1];
    }
};
""",
            trace=r"""
function run(G) {
  const m = G.length, n = G[0].length, D = [[0, 1], [0, -1], [1, 0], [-1, 0]], C = G.map(r => r.map(() => Infinity)), AR = G.map(r => r.map(x => ' →←↓↑'[x])); C[0][0] = 0; const Q = [[0, 0]]; const V = (p, h) => [A.grid('arrows', AR, { hl: { [p.join(',')]: 'cur' } }), A.grid('cost', C.map(r => r.map(x => (x === Infinity ? '' : x))), { hl: { ...h, [p.join(',')]: 'cur' } }), A.arr('deque', Q.map(q => `(${q})`), { noIdx: true })]; A.step('The start costs nothing.', V([0, 0], {})); while (Q.length) { const [a, b] = Q.shift(), h = {}; D.forEach(([x, y], d) => { const r = a + x, c = b + y; if (r < 0 || c < 0 || r >= m || c >= n) return; const s = G[a][b] === d + 1 ? 0 : 1; if (C[a][b] + s >= C[r][c]) return; C[r][c] = C[a][b] + s; h[`${r},${c}`] = s ? 'alt' : 'ok'; if (s) Q.push([r, c]); else Q.unshift([r, c]); }); if (Object.keys(h).length) A.step(`From (${a}, ${b}) with cost ${C[a][b]}: ${Object.entries(h).map(([k, v]) => `(${k}) ${v === 'ok' ? 'for free' : 'for 1 more'}`).join(', ')}.`, V([a, b], h)); } A.step(`Smallest cost: ${C[m - 1][n - 1]}.`, A.text('Result', C[m - 1][n - 1], 'ok'));
}
A.scenario('Two rows against you', '3 × 3', () => run([[1, 1, 1], [2, 2, 2], [1, 1, 1]]));
A.scenario('Free path', '3 × 3', () => run([[1, 1, 3], [3, 2, 2], [1, 1, 4]]));
""",
        ),
    ],
)
