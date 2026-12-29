"""1976. Number of Ways to Arrive at Destination"""

PROBLEM = dict(
    num=1976,
    slug='number-of-ways-to-arrive-at-destination',
    title='Number of Ways to Arrive at Destination',
    diff='Medium',
    topic='Shortest Path',
    spec=r"""
`roads[i] = [u, v, time]` are roads in both directions between `n` intersections. Return in how many ways one can travel from 0 to `n - 1` in the shortest possible time, modulo `10^9 + 7`.

**Example**
```
n = 7, roads = [[0,6,7],[0,1,2],[1,2,3],[1,3,3],[6,3,3],[3,5,1],[6,5,1],[2,5,1],[0,4,5],[4,6,2]] → 4
n = 2, roads = [[1,0,10]] → 1
```

**Constraints**
* `1 <= n <= 200`, times up to `10^9`
""",
    test=r"""
static CountShortestPaths solution;

TEST(examples) {
    expectEqual(4, solution.countPaths(7, {{0, 6, 7},
                                           {0, 1, 2},
                                           {1, 2, 3},
                                           {1, 3, 3},
                                           {6, 3, 3},
                                           {3, 5, 1},
                                           {6, 5, 1},
                                           {2, 5, 1},
                                           {0, 4, 5},
                                           {4, 6, 2}}));
    expectEqual(1, solution.countPaths(2, {{1, 0, 10}}));
    expectEqual(1, solution.countPaths(1, {}));
    expectEqual(
        2, solution.countPaths(4, {{0, 1, 1000000000}, {0, 2, 1000000000}, {1, 3, 1000000000}, {2, 3, 1000000000}}));
}
""",
    versions=[
        dict(
            name='Floyd-Warshall with counters',
            idea='Allow one intermediate node after another and combine the ways.',
            approach=r"""
**All pairs.** For each intermediate node `k`, a pair `(i, j)` can use the ways from `i` to `k` times the ways from `k` to `j`. A shorter time replaces the counter, an equal one adds to it. Every shortest path is counted once, namely when its largest inner node is `k`.

* Time: **O(n³)** — three nested loops; 8 million steps for 200 nodes.
* Space: **O(n²)** — two tables.
""",
            code=r"""
class CountShortestPaths {
public:
    int countPaths(int n, const std::vector<std::vector<int>>& roads) {
        long long far = LLONG_MAX / 4;
        std::vector<std::vector<long long>> time(n, std::vector<long long>(n));
        std::vector<std::vector<long long>> ways(n, std::vector<long long>(n));
        for (int i = 0; i < n; ++i) {
            std::fill(time[i].begin(), time[i].end(), far);
            time[i][i] = 0;
            ways[i][i] = 1;
        }
        for (const std::vector<int>& r : roads) {
            time[r[0]][r[1]] = time[r[1]][r[0]] = r[2];
            ways[r[0]][r[1]] = ways[r[1]][r[0]] = 1;
        }
        for (int k = 0; k < n; ++k) {
            for (int i = 0; i < n; ++i) {
                for (int j = 0; j < n; ++j) {
                    if (i == k || j == k || time[i][k] + time[k][j] >= far) continue;
                    long long t = time[i][k] + time[k][j], w = ways[i][k] * ways[k][j] % 1'000'000'007;
                    if (t < time[i][j]) {
                        time[i][j] = t;
                        ways[i][j] = w;
                    } else if (t == time[i][j]) ways[i][j] = (ways[i][j] + w) % 1'000'000'007;
                }
            }
        }
        return static_cast<int>(ways[0][n - 1]);
    }
};
""",
            tc='n3',
            sc='n2',
            trace=r"""
function run(n, R, P) {
  const T = [...Array(n)].map((_, i) => [...Array(n)].map((_, j) => (i === j ? 0 : Infinity))), W = T.map((r, i) => r.map((_, j) => +(i === j))); R.forEach(([a, b, t]) => { T[a][b] = T[b][a] = t; W[a][b] = W[b][a] = 1; }); const V = (k, h) => [A.graph('roads with times', P.map(([x, y], i) => ({ id: i, label: i, x, y })), R, { hl: { [k]: 'cur' } }), A.grid('time', T.map(r => r.map(x => (x === Infinity ? '' : x))), { hl: h }), A.grid('ways', W, { hl: h })]; A.step('Start with the direct roads.', V(-1, {})); for (let k = 0; k < n; k++) { const h = {}; for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) { if (i === k || j === k || T[i][k] + T[k][j] === Infinity) continue; const t = T[i][k] + T[k][j], w = W[i][k] * W[k][j]; if (t < T[i][j]) { T[i][j] = t; W[i][j] = w; h[`${i},${j}`] = 'cur'; } else if (t === T[i][j] && i !== j) { W[i][j] += w; h[`${i},${j}`] = 'ok'; } } A.step(`Allow ways through ${k}: ${Object.keys(h).length} entries change.`, V(k, h)); } A.step(`${W[0][n - 1]} ways from 0 to ${n - 1}.`, A.text('Result', W[0][n - 1], 'ok'));
}
A.scenario('Two equal ways', '4 intersections', () => run(4, [[0, 1, 2], [0, 2, 3], [1, 3, 4], [2, 3, 3], [1, 2, 2]], [[40, 120], [190, 40], [190, 200], [340, 120]]));
""",
        ),
        dict(
            name='Dijkstra with counters',
            idea='When a node is reached equally fast in another way, add the number of ways.',
            approach=r"""
**Count along the way.** Dijkstra finishes the nodes in the order of their distance. For each edge: a shorter time replaces both time and number of ways; an equal time adds the ways of the current node. All times are positive, so the counter of a node is final when it is taken from the heap.

* Time: **O(e log e)** — heap operations for `e` roads.
* Space: **O(n + e)** — adjacency lists and heap.
""",
            code=r"""
class CountShortestPaths {
public:
    int countPaths(int n, const std::vector<std::vector<int>>& roads) {
        std::vector<std::vector<std::vector<int>>> next(n);
        for (const std::vector<int>& r : roads) {
            next[r[0]].push_back({r[1], r[2]});
            next[r[1]].push_back({r[0], r[2]});
        }
        std::vector<long long> time(n);
        std::vector<int> ways(n);
        std::fill(time.begin(), time.end(), LLONG_MAX);
        time[0] = 0;
        ways[0] = 1;
        auto queueOrder = [](const std::vector<long long>& a, const std::vector<long long>& b) { return a[0] > b[0]; };
        std::priority_queue<std::vector<long long>, std::vector<std::vector<long long>>, decltype(queueOrder)> queue(
            queueOrder);
        queue.push({0, 0});
        while (!queue.empty()) {
            std::vector<long long> p = queue.top();
            queue.pop();
            int node = static_cast<int>(p[1]);
            if (p[0] > time[node]) continue;
            for (const std::vector<int>& e : next[node]) {
                long long t = p[0] + e[1];
                if (t < time[e[0]]) {
                    time[e[0]] = t;
                    ways[e[0]] = ways[node];
                    queue.push({t, e[0]});
                } else if (t == time[e[0]]) ways[e[0]] = (ways[e[0]] + ways[node]) % 1'000'000'007;
            }
        }
        return ways[n - 1];
    }
};
""",
            trace=r"""
function run(n, R, P) {
  const D = new Array(n).fill(Infinity), W = new Array(n).fill(0), F = {}, N = P.map(([x, y], i) => ({ id: i, label: i, x, y })), E = R.map(r => [r[0], r[1], r[2]]); D[0] = 0; W[0] = 1; const V = h => [A.graph('roads with times', N, E, { hl: { ...F, ...h } }), A.arr('shortest time', D.map(x => (x === Infinity ? '' : x))), A.arr('ways', W)]; A.step('Start at 0 with one way.', V({ 0: 'cur' })); for (;;) { let u = -1; for (let i = 0; i < n; i++) if (!F[i] && D[i] < Infinity && (u < 0 || D[i] < D[u])) u = i; if (u < 0) break; F[u] = 'sel'; const t = [], h = { [u]: 'cur' }; for (const [a, b, w] of R) { if (a !== u && b !== u) continue; const v = a === u ? b : a, x = D[u] + w; if (x < D[v]) { D[v] = x; W[v] = W[u]; t.push(`${v} in ${x} with ${W[u]} way${W[u] > 1 ? 's' : ''}`); h[v] = 'alt'; } else if (x === D[v]) { W[v] += W[u]; t.push(`${v} equally fast, add ${W[u]}`); h[v] = 'ok'; } } A.step(`Finish ${u} (time ${D[u]}): ${t.join('; ') || 'nothing improves'}.`, V(h)); } A.step(`${W[n - 1]} way${W[n - 1] === 1 ? '' : 's'} with time ${D[n - 1]}.`, A.text('Result', W[n - 1], 'ok'));
}
A.scenario('Seven intersections', '10 roads', () => run(7, [[0, 6, 7], [0, 1, 2], [1, 2, 3], [1, 3, 3], [6, 3, 3], [3, 5, 1], [6, 5, 1], [2, 5, 1], [0, 4, 5], [4, 6, 2]], [[30, 120], [120, 40], [210, 30], [230, 110], [120, 215], [320, 70], [320, 180]]));
A.scenario('Two equal ways', '4 intersections', () => run(4, [[0, 1, 2], [0, 2, 3], [1, 3, 4], [2, 3, 3], [1, 2, 2]], [[40, 120], [190, 40], [190, 200], [340, 120]]));
""",
        ),
    ],
)
