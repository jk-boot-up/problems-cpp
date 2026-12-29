"""2608. Shortest Cycle in a Graph"""

PROBLEM = dict(
    num=2608,
    slug='shortest-cycle-in-a-graph',
    title='Shortest Cycle in a Graph',
    diff='Hard',
    topic='Graph BFS',
    spec=r"""
Return the length of the shortest cycle in an undirected graph, or `-1` if there is none.

**Example**
```
n = 7, [[0,1],[1,2],[2,0],[3,4],[4,5],[5,6],[6,3]] → 3
n = 4, [[0,1],[0,2]]                               → -1
```

**Constraints**
* up to `1000` vertices and edges
""",
    test=r"""
static ShortestCycle solution;

TEST(examples) {
    expectEqual(3, solution.findShortestCycle(7, {{0, 1}, {1, 2}, {2, 0}, {3, 4}, {4, 5}, {5, 6}, {6, 3}}));
    expectEqual(-1, solution.findShortestCycle(4, {{0, 1}, {0, 2}}));
    expectEqual(4, solution.findShortestCycle(6, {{0, 1}, {1, 2}, {2, 3}, {3, 4}, {4, 5}, {5, 0}, {1, 4}}));
}
""",
    versions=[
        dict(
            name='Leave out each edge',
            idea='The shortest cycle through an edge is this edge plus the shortest other way between its ends.',
            approach=r"""
**One edge after the other.** Ignore the edge `(a, b)` and search the shortest way from `a` to `b`. Together with the edge, it forms a cycle.

* Time: **O(m · (n + m))** — one search per edge.
* Space: **O(n + m)** — lists, distances and queue.
""",
            code=r"""
class ShortestCycle {
public:
    int findShortestCycle(int n, const std::vector<std::vector<int>>& edges) {
        std::vector<std::vector<int>> graph(n);
        for (const std::vector<int>& e : edges) {
            graph[e[0]].push_back(e[1]);
            graph[e[1]].push_back(e[0]);
        }
        int best = INT_MAX;
        for (const std::vector<int>& e : edges) {
            int way = distance(graph, e[0], e[1]);
            if (way > 0) best = std::min(best, way + 1);
        }
        return best == INT_MAX ? -1 : best;
    }

private:
    int distance(const std::vector<std::vector<int>>& graph, int a, int b) {
        std::vector<int> dist(graph.size(), -1);
        dist[a] = 0;
        std::queue<int> queue;
        queue.push(a);
        while (!queue.empty()) {
            int u = queue.front();
            queue.pop();
            for (int v : graph[u]) {
                if (dist[v] >= 0 || (u == a && v == b)) continue;  // the edge itself is not allowed
                dist[v] = dist[u] + 1;
                queue.push(v);
            }
        }
        return dist[b];
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(P, E) {
  let b = Infinity; const N = P.map(([x, y], i) => ({ id: i, x, y })); A.step('Leave out one edge at a time.', A.graph('graph', N, E)); E.forEach(([a, c], i) => { const R = E.filter((_, j) => j !== i), D = { [a]: 0 }, p = {}, Q = [a]; for (const u of Q) for (const [x, y] of R) { const v = x === u ? y : y === u ? x : -1; if (v >= 0 && !(v in D)) { D[v] = D[u] + 1; p[v] = u; Q.push(v); } } const o = c in D, H = {}; if (o) { b = Math.min(b, D[c] + 1); for (let u = c; u !== undefined; u = p[u]) H[u] = 'ok'; } A.step(`Without ${a}–${c}: ${o ? `another way of length ${D[c]}, cycle ${D[c] + 1}` : 'no other way'}.`, A.graph('graph', N, R, { hl: { ...H, [a]: 'cur', [c]: 'cur' } }), A.vars({ best: b === Infinity ? '–' : b })); }); A.step(b < Infinity ? `The shortest cycle has length ${b}.` : 'There is no cycle.', A.text('Result', b < Infinity ? b : -1, b < Infinity ? 'ok' : 'bad'));
}
A.scenario('Two cycles', '7 vertices', () => run([[50, 50], [130, 50], [90, 130], [200, 50], [290, 50], [290, 140], [200, 140]], [[0, 1], [1, 2], [2, 0], [3, 4], [4, 5], [5, 6], [6, 3]]));
""",
        ),
        dict(
            name='Breadth-first search from each vertex',
            idea='When the search meets an already visited vertex on another way, it has found a cycle.',
            approach=r"""
**Two ways meet.** During a search from `s`, let `u` see a visited vertex `v` that is not its parent. Then both ways from `s` together with this edge have the length `dist[u] + dist[v] + 1`. This is never shorter than a real cycle, and for a start on the shortest cycle, it is exactly its length.

* Time: **O(n · (n + m))** — one search per vertex.
* Space: **O(n + m)** — lists, distances and queue.
""",
            code=r"""
class ShortestCycle {
public:
    int findShortestCycle(int n, const std::vector<std::vector<int>>& edges) {
        std::vector<std::vector<int>> graph(n);
        for (const std::vector<int>& e : edges) {
            graph[e[0]].push_back(e[1]);
            graph[e[1]].push_back(e[0]);
        }
        int best = INT_MAX;
        for (int s = 0; s < n; ++s) {
            std::vector<int> dist(n);
            std::vector<int> parent(n);
            std::fill(dist.begin(), dist.end(), -1);
            dist[s] = 0;
            parent[s] = -1;
            std::queue<int> queue;
            queue.push(s);
            while (!queue.empty()) {
                int u = queue.front();
                queue.pop();
                for (int v : graph[u]) {
                    if (dist[v] < 0) {
                        dist[v] = dist[u] + 1;
                        parent[v] = u;
                        queue.push(v);
                    } else if (v != parent[u]) best = std::min(best, dist[u] + dist[v] + 1);
                }
            }
        }
        return best == INT_MAX ? -1 : best;
    }
};
""",
            trace=r"""
function run(P, E) {
  const n = P.length; let b = Infinity; const G = (D, h) => A.graph('vertex: distance', P.map(([x, y], i) => ({ id: i, label: D && D[i] >= 0 ? `${i}: ${D[i]}` : i, x, y })), E, { hl: h }); A.step('Search from every vertex.', G()); for (let s = 0; s < n; s++) { const D = new Array(n).fill(-1), Q = [s], p = [], H = { [s]: 'cur' }; D[s] = 0; p[s] = -1; let c = Infinity, w = null; for (const u of Q) for (const [x, y] of E) { const v = x === u ? y : y === u ? x : -1; if (v < 0) continue; if (D[v] < 0) { D[v] = D[u] + 1; p[v] = u; Q.push(v); H[v] = 'sel'; } else if (v !== p[u] && D[u] + D[v] + 1 < c) { c = D[u] + D[v] + 1; w = [u, v]; } } b = Math.min(b, c); if (w) { H[w[0]] = H[w[1]] = 'ok'; H[s] = 'cur'; } A.step(w ? `Start ${s}: ${w[0]} and ${w[1]} meet, ${D[w[0]]} + ${D[w[1]]} + 1 = ${c}.` : `Start ${s}: no two ways meet.`, G(D, H), A.vars({ best: b === Infinity ? '–' : b })); } A.step(b < Infinity ? `The shortest cycle has length ${b}.` : 'There is no cycle.', A.text('Result', b < Infinity ? b : -1, b < Infinity ? 'ok' : 'bad'));
}
A.scenario('Two cycles', '7 vertices', () => run([[50, 50], [130, 50], [90, 130], [200, 50], [290, 50], [290, 140], [200, 140]], [[0, 1], [1, 2], [2, 0], [3, 4], [4, 5], [5, 6], [6, 3]]));
A.scenario('No cycle', '4 vertices', () => run([[150, 40], [60, 130], [150, 130], [240, 130]], [[0, 1], [0, 2], [0, 3]]));
""",
        ),
    ],
)
