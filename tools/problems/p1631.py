"""1631. Path With Minimum Effort"""

PROBLEM = dict(
    num=1631,
    slug='path-with-minimum-effort',
    title='Path With Minimum Effort',
    diff='Medium',
    topic='Shortest Path',
    spec=r"""
In a grid of heights, a route goes from the top-left to the bottom-right, moving up/down/left/right. Its **effort** is the largest absolute
height difference between two consecutive cells. Return the minimum effort.

**Example**
```
[[1,2,2],[3,8,2],[5,3,5]] → 2
[[1,2,3],[3,8,4],[5,3,5]] → 1
```

**Constraints**
* `1 <= rows, cols <= 100`, `1 <= heights <= 10^6`
""",
    test=r"""
static PathWithMinimumEffort solution;

TEST(examples) {
    expectEqual(2, solution.minimumEffortPath({{1, 2, 2}, {3, 8, 2}, {5, 3, 5}}));
    expectEqual(1, solution.minimumEffortPath({{1, 2, 3}, {3, 8, 4}, {5, 3, 5}}));
    expectEqual(0, solution.minimumEffortPath(
                       {{1, 2, 1, 1, 1}, {1, 2, 1, 2, 1}, {1, 2, 1, 2, 1}, {1, 2, 1, 2, 1}, {1, 1, 1, 2, 1}}));
    expectEqual(0, solution.minimumEffortPath({{5}}));
}
""",
    versions=[
        dict(
            name='Binary search with a flood',
            idea='Guess the largest allowed step and test whether the goal can be reached.',
            approach=r"""
**Yes or no question.** With a higher limit, more cells can be reached, so the smallest working limit is found by binary search. Each test is a simple search that only takes steps up to the limit.

* Time: **O(m · n · log H)** — `H` is the largest height; each test visits every cell at most once.
* Space: **O(m · n)** — marks and stack.
""",
            code=r"""
class PathWithMinimumEffort {
public:
    int minimumEffortPath(const std::vector<std::vector<int>>& heights) {
        int low = 0, high = 1'000'000;
        while (low < high) {
            int limit = std::midpoint(low, high);
            if (reaches(heights, limit)) high = limit;
            else low = limit + 1;
        }
        return low;
    }

private:
    bool reaches(const std::vector<std::vector<int>>& h, int limit) {
        int m = std::ssize(h), n = std::ssize(h[0]);
        std::vector<bool> seen(m * n);
        std::stack<int> stack;
        stack.push(0);
        seen[0] = true;
        while (!stack.empty()) {
            int cell = stack.top();
            stack.pop();
            for (const std::vector<int>& d : std::vector<std::vector<int>>{{-1, 0}, {1, 0}, {0, -1}, {0, 1}}) {
                int r = cell / n + d[0], c = cell % n + d[1];
                if (r < 0 || c < 0 || r == m || c == n || seen[r * n + c]) continue;
                if (std::abs(h[r][c] - h[cell / n][cell % n]) > limit) continue;
                seen[r * n + c] = true;
                stack.push(r * n + c);
            }
        }
        return seen[m * n - 1];
    }
};
""",
            tc='nlogn',
            sc='n2',
            trace=r"""
function run(H) {
  const m = H.length, n = H[0].length; let l = 0, h = Math.max(...H.flat()) - Math.min(...H.flat()); A.step(`The answer is between 0 and ${h}, the largest difference here.`, A.grid('heights', H), A.vars({ low: l, high: h })); while (l < h) { const k = (l + h) >> 1, S = new Set(['0,0']), Q = [[0, 0]]; while (Q.length) { const [r, c] = Q.pop(); for (const [a, b] of [[r - 1, c], [r + 1, c], [r, c - 1], [r, c + 1]]) if (H[a]?.[b] !== undefined && !S.has(`${a},${b}`) && Math.abs(H[a][b] - H[r][c]) <= k) { S.add(`${a},${b}`); Q.push([a, b]); } } const o = S.has(`${m - 1},${n - 1}`); A.step(`Limit ${k}: ${S.size} cells are reached, the goal is ${o ? '' : 'not '}among them.`, A.grid('heights', H, { hl: Object.fromEntries([...S].map(x => [x, o ? 'ok' : 'bad'])) }), A.vars({ low: l, high: h, limit: k })); if (o) h = k; else l = k + 1; A.step(o ? 'Try a smaller limit.' : 'A larger limit is needed.', A.vars({ low: l, high: h })); } A.step(`Smallest effort ${l}.`, A.text('Result', l, 'ok'));
}
A.scenario('Effort 2', '3 × 3', () => run([[1, 2, 2], [3, 8, 2], [5, 3, 5]]));
A.scenario('Effort 1', '3 × 3', () => run([[1, 2, 3], [3, 8, 4], [5, 3, 5]]));
""",
        ),
        dict(
            name='Dijkstra on the max edge',
            idea="Dijkstra where a path's cost is its largest single step instead of the sum of steps.",
            approach=r"""
**Minimax Dijkstra.** Extending a path can only keep or raise its maximum step, so the greedy order of Dijkstra still holds. Store
`effort[cell]`, pop the cell with the smallest effort, and relax each neighbour with `max(effort[cell], |height difference|)`.

* Time: **O(mn log(mn))** — each cell can be added to the heap by each of its neighbours.
* Space: **O(mn)** — the heap and one effort per cell.
""",
            code=r"""
class PathWithMinimumEffort {
public:
    int minimumEffortPath(const std::vector<std::vector<int>>& heights) {
        int m = std::ssize(heights), n = std::ssize(heights[0]);
        std::vector<std::vector<int>> effort(m, std::vector<int>(n, INT_MAX));
        effort[0][0] = 0;
        auto heapOrder = [](const std::vector<int>& a, const std::vector<int>& b) { return a[0] > b[0]; };
        std::priority_queue<std::vector<int>, std::vector<std::vector<int>>, decltype(heapOrder)> heap(heapOrder);
        heap.push({0, 0, 0});
        std::vector<std::vector<int>> dirs = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};
        while (!heap.empty()) {
            std::vector<int> top = heap.top();
            heap.pop();
            int e = top[0], r = top[1], c = top[2];
            if (e > effort[r][c]) continue;
            if (r == m - 1 && c == n - 1) return e;
            for (const std::vector<int>& d : dirs) {
                int nr = r + d[0], nc = c + d[1];
                if (nr < 0 || nc < 0 || nr >= m || nc >= n) continue;
                int ne = std::max(e, std::abs(heights[nr][nc] - heights[r][c]));
                if (ne < effort[nr][nc]) {
                    effort[nr][nc] = ne;
                    heap.push({ne, nr, nc});
                }
            }
        }
        return 0;
    }
};
""",
            trace=r"""
function run(h) {
  const m = h.length, n = h[0].length, eff = h.map(r => r.map(() => '∞')), done = {};
  eff[0][0] = 0;
  A.step('effort[cell] = the smallest possible largest step to reach it. Expand the cell with the smallest effort first.', A.grid('heights', h), A.grid('effort', eff, { hl: { '0,0': 'cur' } }));
  const heap = [[0, 0, 0]];
  while (heap.length) {
    heap.sort((a, b) => a[0] - b[0]); const [e, r, c] = heap.shift();
    if (done[`${r},${c}`]) continue; done[`${r},${c}`] = 'dim';
    if (r === m - 1 && c === n - 1) { A.step(`The bottom-right is reached with effort ${e}.`, A.grid('effort', eff, { hl: { ...done, [`${r},${c}`]: 'ok' } }), A.text('Result', e, 'ok')); return; }
    const upd = {};
    [[1, 0], [-1, 0], [0, 1], [0, -1]].forEach(([dr, dc]) => { const a = r + dr, b = c + dc; if (a < 0 || b < 0 || a >= m || b >= n || done[`${a},${b}`]) return; const ne = Math.max(e, Math.abs(h[a][b] - h[r][c])); if (eff[a][b] === '∞' || ne < eff[a][b]) { eff[a][b] = ne; heap.push([ne, a, b]); upd[`${a},${b}`] = 'ok'; } });
    A.step(`Settle (${r},${c}) with effort ${e}. ${Object.keys(upd).length ? `Improve ${Object.keys(upd).map(k => `(${k})`).join(', ')}.` : 'No neighbour improves.'}`, A.grid('effort', eff, { hl: { ...done, [`${r},${c}`]: 'cur', ...upd } }));
  }
}
A.scenario('Example', '3 × 3', () => run([[1, 2, 2], [3, 8, 2], [5, 3, 5]]));
""",
        ),
    ],
)
