"""2065. Maximum Path Quality of a Graph"""

PROBLEM = dict(
    num=2065,
    slug='maximum-path-quality-of-a-graph',
    title='Maximum Path Quality of a Graph',
    diff='Hard',
    topic='Backtracking',
    spec=r"""
A path starts and ends at node 0 and takes at most `maxTime` seconds; nodes and edges can be used several times. Its quality is the sum of the values of all different nodes on it. Return the largest quality. Each node has at most four edges, and each edge takes at least 10 seconds.

**Example**
```
values = [0,32,10,43], [[0,1,10],[1,2,15],[0,3,10]], maxTime = 49 → 75
```

**Constraints**
* up to `1000` nodes and `2000` edges, `10 <= time, maxTime <= 100`
""",
    test=r"""
static MaximumPathQuality solution;

TEST(examples) {
    expectEqual(75, solution.maximalPathQuality({0, 32, 10, 43}, {{0, 1, 10}, {1, 2, 15}, {0, 3, 10}}, 49));
    expectEqual(25, solution.maximalPathQuality({5, 10, 15, 20}, {{0, 1, 10}, {1, 2, 10}, {0, 3, 10}}, 30));
    expectEqual(7, solution.maximalPathQuality({1, 2, 3, 4}, {{0, 1, 10}, {1, 2, 11}, {2, 3, 12}, {1, 3, 13}}, 50));
    expectEqual(5, solution.maximalPathQuality({5}, {}, 10));
}
""",
    versions=[
        dict(
            name='Walk in all directions',
            idea='Follow every edge as long as there is time and check at node 0.',
            approach=r"""
**Plain backtracking.** No preparation; the quality only counts when the walk is back at node 0. Many walks end somewhere without having enough time to return.

* Time: **O(4^(T/10))** — at most ten edges with four choices each.
* Space: **O(n + m)** — the graph.
""",
            code=r"""
class MaximumPathQuality {
    std::vector<std::vector<std::vector<int>>> graph;
    int best = 0;

public:
    int maximalPathQuality(const std::vector<int>& values, const std::vector<std::vector<int>>& edges, int maxTime) {
        graph = {};
        best = 0;
        for (int i = 0; i < std::ssize(values); ++i) graph.emplace_back();
        for (const std::vector<int>& e : edges) {
            graph[e[0]].push_back({e[1], e[2]});
            graph[e[1]].push_back({e[0], e[2]});
        }
        std::vector<int> valuesCopy = values;
        walk(valuesCopy, 0, maxTime, 0);
        return best;
    }

private:
    void walk(std::vector<int>& values, int u, int left, int quality) {
        int value = values[u];
        values[u] = 0;  // the value counts only once
        quality += value;
        if (u == 0) best = std::max(best, quality);
        for (const std::vector<int>& e : graph[u])
            if (e[1] <= left) walk(values, e[0], left - e[1], quality);
        values[u] = value;
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(V, E, T, P) {
  const N = P.map(([x, y], i) => ({ id: i, label: `${i}: ${V[i]}`, x, y })), S = []; let b = 0; A.step('Follow every edge as long as there is time.', A.graph('graph', N, E)); const f = (u, l) => { S.push(u); const q = [...new Set(S)].reduce((s, x) => s + V[x], 0); if (!u) b = Math.max(b, q); A.step(`Walk ${S.join(' → ')}: ${l} seconds left. ${u ? 'Not at node 0' : `Back at 0 with quality ${q}`}.`, A.graph('graph', N, E, { hl: { ...Object.fromEntries(S.map(x => [x, 'ok'])), [u]: 'cur' } }), A.vars({ best: b })); for (const [x, y, t] of E) { const v = x === u ? y : y === u ? x : -1; if (v >= 0 && t <= l) f(v, l - t); } S.pop(); }; f(0, T); A.step(`Best quality ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Only one branch fits', 'maxTime = 30', () => run([5, 10, 15, 20], [[0, 1, 10], [1, 2, 10], [0, 3, 10]], 30, [[180, 40], [80, 100], [80, 200], [300, 100]]));
""",
        ),
        dict(
            name='Walk only if there is time to return',
            idea='Use the shortest ways back to node 0 to cut off hopeless walks early.',
            approach=r"""
**Backtracking with a return time.** Dijkstra first gives the shortest time from each node back to 0. During the walk, an edge is only taken if afterwards the way home still fits. A counter per node makes sure that values count only at the first visit.

* Time: **O(4^(T/10))** — `T` is `maxTime`: at most ten edges with four choices; plus O(m log n) for Dijkstra.
* Space: **O(n + m)** — graph and distances.
""",
            code=r"""
class MaximumPathQuality {
    std::vector<std::vector<std::vector<int>>> graph;
    std::vector<int> values;
    std::vector<int> home;
    std::vector<int> visits;
    int best = 0;

public:
    int maximalPathQuality(const std::vector<int>& values, const std::vector<std::vector<int>>& edges, int maxTime) {
        int n = std::ssize(values);
        this->values = values;
        graph = {};
        best = 0;
        for (int i = 0; i < n; ++i) graph.emplace_back();
        for (const std::vector<int>& e : edges) {
            graph[e[0]].push_back({e[1], e[2]});
            graph[e[1]].push_back({e[0], e[2]});
        }
        home.assign(n, INT_MAX / 2);
        auto queueOrder = [](const std::vector<int>& a, const std::vector<int>& b) { return a[1] > b[1]; };
        std::priority_queue<std::vector<int>, std::vector<std::vector<int>>, decltype(queueOrder)> queue(queueOrder);
        queue.push({0, 0});
        while (!queue.empty()) {
            std::vector<int> top = queue.top();
            queue.pop();
            if (home[top[0]] <= top[1]) continue;
            home[top[0]] = top[1];
            for (const std::vector<int>& e : graph[top[0]]) queue.push({e[0], top[1] + e[1]});
        }
        visits = std::vector<int>(n);
        walk(0, maxTime, 0);
        return best;
    }

private:
    void walk(int u, int left, int quality) {
        if (visits[u]++ == 0) quality += values[u];
        best = std::max(best, quality);  // the way home always fits
        for (const std::vector<int>& e : graph[u])
            if (left - e[1] >= home[e[0]]) walk(e[0], left - e[1], quality);
        --visits[u];
    }
};
""",
            trace=r"""
function run(V, E, T, P) {
  const n = V.length, D = V.map(() => Infinity); D[0] = 0; for (let k = 0; k < n; k++) for (const [a, b, t] of E) { D[b] = Math.min(D[b], D[a] + t); D[a] = Math.min(D[a], D[b] + t); } const N = P.map(([x, y], i) => ({ id: i, label: `${i}: ${V[i]}`, x, y })), S = []; let b = 0; A.step('Each node shows its number and value, each edge its time.', A.graph('graph', N, E)); A.step('Shortest time back to node 0.', A.graph('graph', N, E), A.arr('home', D)); const G = u => A.graph('graph', N, E, { hl: { ...Object.fromEntries(S.map(x => [x, 'ok'])), [u]: 'cur' } }); const f = (u, l) => { S.push(u); const q = [...new Set(S)].reduce((s, x) => s + V[x], 0), w = q > b; b = Math.max(b, q); A.step(`Walk ${S.join(' → ')}: quality ${q}, ${l} seconds left, ${D[u]} needed for the way home.`, G(u), A.vars({ best: b })); for (const [x, y, t] of E) { const v = x === u ? y : y === u ? x : -1; if (v >= 0 && l - t >= D[v]) f(v, l - t); } S.pop(); }; f(0, T); A.step(`Best quality ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Two branches fit', 'maxTime = 49', () => run([0, 32, 10, 43], [[0, 1, 10], [1, 2, 15], [0, 3, 10]], 49, [[180, 40], [80, 100], [80, 200], [300, 100]]));
A.scenario('Only one branch fits', 'maxTime = 30', () => run([5, 10, 15, 20], [[0, 1, 10], [1, 2, 10], [0, 3, 10]], 30, [[180, 40], [80, 100], [80, 200], [300, 100]]));
""",
        ),
    ],
)
