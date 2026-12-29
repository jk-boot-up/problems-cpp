"""2503. Maximum Number of Points From Grid Queries"""

PROBLEM = dict(
    num=2503,
    slug='maximum-number-of-points-from-grid-queries',
    title='Maximum Number of Points From Grid Queries',
    diff='Hard',
    topic='Heap',
    spec=r"""
For each query `q`, begin in the upper left cell. A cell can be entered only if its value is less than `q`; each new cell gives one point. Moves go in four directions. Return the largest number of points for each query.

**Example**
```
[[1,2,3],[2,5,7],[3,5,1]], [5,6,2] → [5,8,1]
[[5,2,1],[1,1,2]], [3]             → [0]
```

**Constraints**
* up to `10^5` cells and `10^4` queries
""",
    test=r"""
static GridQueries solution;

TEST(examples) {
    expectEqual({5, 8, 1}, solution.maxPoints({{1, 2, 3}, {2, 5, 7}, {3, 5, 1}}, {5, 6, 2}));
    expectEqual({0}, solution.maxPoints({{5, 2, 1}, {1, 1, 2}}, {3}));
    expectEqual({4, 4, 1}, solution.maxPoints({{1, 2}, {3, 4}}, {9, 5, 2}));
}
""",
    versions=[
        dict(
            name='One search per query',
            idea='Begin a new breadth-first search for each query.',
            approach=r"""
**Brute force.** Every query visits the same small cells again.

* Time: **O(k · N)** — one search per query.
* Space: **O(N)** — marks and queue.
""",
            code=r"""
class GridQueries {
public:
    std::vector<int> maxPoints(const std::vector<std::vector<int>>& grid, const std::vector<int>& queries) {
        std::vector<int> out(queries.size());
        for (int q = 0; q < std::ssize(out); ++q) out[q] = reach(grid, queries[q]);
        return out;
    }

private:
    int reach(const std::vector<std::vector<int>>& grid, int limit) {
        int m = std::ssize(grid), n = std::ssize(grid[0]), points = 0;
        if (grid[0][0] >= limit) return 0;
        std::vector<std::vector<bool>> seen(m, std::vector<bool>(n));
        seen[0][0] = true;
        std::queue<std::vector<int>> queue;
        queue.push({0, 0});
        while (!queue.empty()) {
            std::vector<int> cell = std::move(queue.front());
            queue.pop();
            ++points;
            for (int d = 0; d < 4; ++d) {
                int r = cell[0] + (d - 1) % 2, c = cell[1] + (d - 2) % 2;
                if (r < 0 || c < 0 || r == m || c == n || seen[r][c] || grid[r][c] >= limit) continue;
                seen[r][c] = true;
                queue.push({r, c});
            }
        }
        return points;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(G, Q) {
  const R = Q.map(() => ''); A.step('Search again from the start for each query.', A.grid('grid', G), A.arr('queries', Q)); Q.forEach((l, k) => { const S = {}; let q = G[0][0] < l ? [[0, 0]] : [], p = 0; if (q.length) S['0,0'] = 'ok'; while (q.length) { const N = []; for (const [r, c] of q) { p++; for (const [a, b] of [[r - 1, c], [r, c - 1], [r + 1, c], [r, c + 1]]) if (G[a]?.[b] < l && !S[`${a},${b}`]) { S[`${a},${b}`] = 'ok'; N.push([a, b]); } } A.step(`Query ${l}: ${p} cell${p > 1 ? 's' : ''} so far.`, A.grid('grid', G, { hl: { ...S, ...Object.fromEntries(q.map(x => [x.join(), 'cur'])) } }), A.arr('answers', R)); q = N; } R[k] = p; A.step(`Query ${l}: ${p} point${p === 1 ? '' : 's'}.`, A.grid('grid', G, { hl: S }), A.arr('answers', R, { hl: { [k]: 'ok' } })); }); A.step('All queries are answered.', A.arr('Result', R));
}
A.scenario('Three queries', '3 × 3', () => run([[1, 2, 3], [2, 5, 7], [3, 5, 1]], [5, 6, 2]));
""",
        ),
        dict(
            name='Answer small queries first',
            idea='A larger query reaches everything that a smaller one does, so the search can simply go on.',
            approach=r"""
**Offline with a heap.** Sort the queries. The heap holds the border of the visited area, smallest value first. For each query, take cells from the heap as long as their value is less than `q` and add their neighbours. The count continues with the next query.

* Time: **O(N log N + k log k)** — `N` cells, `k` queries.
* Space: **O(N + k)** — heap, marks and the order of the queries.
""",
            code=r"""
class GridQueries {
public:
    std::vector<int> maxPoints(const std::vector<std::vector<int>>& grid, const std::vector<int>& queries) {
        int m = std::ssize(grid), n = std::ssize(grid[0]), points = 0;
        std::vector<int> order(queries.size());
        for (int i = 0; i < std::ssize(order); ++i) order[i] = i;
        std::stable_sort(order.begin(), order.end(), [&](int a, int b) { return queries[a] < queries[b]; });
        std::vector<int> out(queries.size());
        std::vector<std::vector<bool>> seen(m, std::vector<bool>(n));
        auto borderOrder = [](const std::vector<int>& a, const std::vector<int>& b) { return a[0] > b[0]; };
        std::priority_queue<std::vector<int>, std::vector<std::vector<int>>, decltype(borderOrder)> border(borderOrder);
        border.push({grid[0][0], 0, 0});
        seen[0][0] = true;
        for (int q : order) {
            while (!border.empty() && border.top()[0] < queries[q]) {
                std::vector<int> cell = border.top();
                border.pop();
                ++points;
                for (int d = 0; d < 4; ++d) {
                    int r = cell[1] + (d - 1) % 2, c = cell[2] + (d - 2) % 2;
                    if (r < 0 || c < 0 || r == m || c == n || seen[r][c]) continue;
                    seen[r][c] = true;
                    border.push({grid[r][c], r, c});
                }
            }
            out[q] = points;
        }
        return out;
    }
};
""",
            trace=r"""
function run(G, Q) {
  const O = Q.map((_, i) => i).sort((a, b) => Q[a] - Q[b]), R = Q.map(() => ''), S = { '0,0': 1 }, D = {}; let B = [[G[0][0], 0, 0]], p = 0; const V = h => [A.grid('grid', G, { hl: { ...Object.fromEntries(B.map(b => [`${b[1]},${b[2]}`, 'alt'])), ...D, ...h } }), A.arr('border values', B.map(b => b[0]), { noIdx: true, hl: { 0: 'cur' } })]; A.step('Sort the queries. The border holds only the start.', A.arr('queries', Q), V({})); for (const q of O) { while (B.length && B[0][0] < Q[q]) { const [v, r, c] = B.shift(); p++; D[`${r},${c}`] = 'ok'; for (const [a, b] of [[r - 1, c], [r, c - 1], [r + 1, c], [r, c + 1]]) if (G[a]?.[b] !== undefined && !S[`${a},${b}`]) { S[`${a},${b}`] = 1; B.push([G[a][b], a, b]); } B.sort((x, y) => x[0] - y[0]); A.step(`${v} is less than ${Q[q]}: enter this cell.`, V({ [`${r},${c}`]: 'cur' }), A.vars({ query: Q[q], points: p })); } R[q] = p; A.step(B.length ? `The smallest border value ${B[0][0]} is not less than ${Q[q]}: ${p} point${p === 1 ? '' : 's'}.` : `All cells are visited: ${p} points.`, V({}), A.arr('queries', Q, { hl: { [q]: 'cur' } }), A.arr('answers', R, { hl: { [q]: 'ok' } })); } A.step('All queries are answered.', A.arr('Result', R));
}
A.scenario('Three queries', '3 × 3', () => run([[1, 2, 3], [2, 5, 7], [3, 5, 1]], [5, 6, 2]));
A.scenario('Start is blocked at first', '2 × 3', () => run([[4, 2, 1], [1, 1, 6]], [3, 7]));
""",
        ),
    ],
)
