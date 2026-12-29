"""1584. Min Cost to Connect All Points"""

PROBLEM = dict(
    num=1584,
    slug='min-cost-to-connect-all-points',
    title='Min Cost to Connect All Points',
    diff='Medium',
    topic='Graph General',
    spec=r"""
Connect all `points` (2-D, integer coordinates) so every pair is linked by some path; connecting two points costs their Manhattan distance
`|x1 - x2| + |y1 - y2|`. Return the minimum total cost.

**Example**
```
[[0,0],[2,2],[3,10],[5,2],[7,0]] → 20
[[3,12],[-2,5],[-4,1]]           → 18
```

**Constraints**
* `1 <= n <= 1000`; all points distinct.
""",
    test=r"""
static MinCostConnectPoints solution;

TEST(examples) {
    expectEqual(20, solution.minCostConnectPoints({{0, 0}, {2, 2}, {3, 10}, {5, 2}, {7, 0}}));
    expectEqual(18, solution.minCostConnectPoints({{3, 12}, {-2, 5}, {-4, 1}}));
    expectEqual(0, solution.minCostConnectPoints({{0, 0}}));
}
""",
    versions=[
        dict(
            name='Sort all connections',
            idea="Kruskal's algorithm: take the shortest connection that joins two groups.",
            approach=r"""
**Union-find.** List all pairs with their distance and sort them. A connection inside one group would be superfluous. After `n - 1` connections, all points belong together. The list of all pairs is large here, since every pair is possible.

* Time: **O(n² log n)** — sorting `n(n-1)/2` pairs.
* Space: **O(n²)** — the pairs.
""",
            code=r"""
class MinCostConnectPoints {
public:
    int minCostConnectPoints(const std::vector<std::vector<int>>& points) {
        int n = std::ssize(points), total = 0;
        std::vector<std::vector<int>> pairs;
        for (int i = 0; i < n; ++i)
            for (int j = i + 1; j < n; ++j)
                pairs.push_back({std::abs(points[i][0] - points[j][0]) + std::abs(points[i][1] - points[j][1]), i, j});
        std::stable_sort(pairs.begin(), pairs.end(),
                         [](const std::vector<int>& a, const std::vector<int>& b) { return a[0] < b[0]; });
        std::vector<int> parent(n);
        for (int i = 0; i < n; ++i) parent[i] = i;
        for (const std::vector<int>& p : pairs) {
            int a = find(parent, p[1]), b = find(parent, p[2]);
            if (a == b) continue;
            parent[a] = b;
            total += p[0];
        }
        return total;
    }

private:
    int find(std::vector<int>& parent, int x) {
        while (parent[x] != x) x = parent[x] = parent[parent[x]];
        return x;
    }
};
""",
            tc='nlogn',
            sc='n2',
            trace=r"""
function run(P) {
  const n = P.length, E = []; for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) E.push([Math.abs(P[i][0] - P[j][0]) + Math.abs(P[i][1] - P[j][1]), i, j]); E.sort((a, b) => a[0] - b[0]); const mx = Math.max(...P.map(p => p[0])), my = Math.max(...P.map(p => p[1])), nx = Math.min(...P.map(p => p[0])), ny = Math.min(...P.map(p => p[1])); const N = P.map((p, i) => ({ id: i, label: String(i), x: 40 + (p[0] - nx) / (mx - nx || 1) * 280, y: 170 - (p[1] - ny) / (my - ny || 1) * 130 })), T = [], F = P.map((_, i) => i), f = x => (F[x] === x ? x : f(F[x])); let t = 0; const V = (e, c) => A.graph('points', N, [...T, ...(e ? [[e[1], e[2], String(e[0]), c]] : [])], { hl: e ? { [e[1]]: c, [e[2]]: c } : {} }); A.step('Sort all pairs by distance.', V(null), A.arr('pairs', E.map(e => `${e[1]}–${e[2]}: ${e[0]}`))); for (let k = 0; k < E.length && T.length < n - 1; k++) { const e = E[k], a = f(e[1]), b = f(e[2]), o = a !== b; if (o) { F[a] = b; t += e[0]; } A.step(o ? `${e[1]}–${e[2]} with ${e[0]} joins two groups.` : `${e[1]} and ${e[2]} are already connected: skip.`, V(e, o ? 'ok' : 'bad'), A.vars({ total: t, connections: T.length + (o ? 1 : 0) })); if (o) T.push([e[1], e[2], String(e[0]), 'ok']); } A.step(`All points are connected with ${t}.`, V(null), A.text('Result', t, 'ok'));
}
A.scenario('Five points', '[[0,0],[2,2],[3,10],[5,2],[7,0]]', () => run([[0, 0], [2, 2], [3, 10], [5, 2], [7, 0]]));
""",
        ),
        dict(
            name="Prim's algorithm (dense O(n²))",
            idea="Prim's algorithm on the complete graph: repeatedly attach the cheapest point not yet connected.",
            approach=r"""
**Array-based Prim.** Keep `best[i]`, the cheapest edge from point `i` into the growing tree. Each round, pick the unconnected point with the
smallest `best`, add its cost, and lower `best[j]` for every other unconnected point through it. A dense graph makes this O(n²) version
faster than a heap.

* Time: **O(n²)** — n rounds, each scanning all points.
* Space: **O(n)** — the best and visited arrays.
""",
            code=r"""
class MinCostConnectPoints {
public:
    int minCostConnectPoints(const std::vector<std::vector<int>>& points) {
        int n = std::ssize(points), total = 0;
        std::vector<int> best(n);
        std::vector<bool> inTree(n);
        std::fill(best.begin(), best.end(), INT_MAX);
        best[0] = 0;
        for (int round = 0; round < n; ++round) {
            int u = -1;
            for (int i = 0; i < n; ++i) {
                if (!inTree[i] && (u < 0 || best[i] < best[u])) u = i;
            }
            inTree[u] = true;
            total += best[u];
            for (int v = 0; v < n; ++v) {
                if (!inTree[v]) {
                    int d = std::abs(points[u][0] - points[v][0]) + std::abs(points[u][1] - points[v][1]);
                    if (d < best[v]) best[v] = d;
                }
            }
        }
        return total;
    }
};
""",
            trace=r"""
function run(pts) {
  const n = pts.length, best = new Array(n).fill(Infinity), inT = new Array(n).fill(false), from = new Array(n).fill(-1), edges = [];
  const nodes = pts.map(([x, y], i) => ({ id: i, label: `${x},${y}`, x: 40 + x * 30, y: 330 - y * 30 }));
  const d = (a, b) => Math.abs(pts[a][0] - pts[b][0]) + Math.abs(pts[a][1] - pts[b][1]);
  best[0] = 0; let total = 0;
  A.step('Grow a tree from the first point, always attaching the point that is cheapest to reach.', A.graph('points', nodes, []));
  for (let r = 0; r < n; r++) {
    let u = -1; for (let i = 0; i < n; i++) if (!inT[i] && (u < 0 || best[i] < best[u])) u = i;
    inT[u] = true; total += best[u]; if (from[u] >= 0) edges.push([from[u], u, best[u], 'ok']);
    for (let v = 0; v < n; v++) if (!inT[v] && d(u, v) < best[v]) { best[v] = d(u, v); from[v] = u; }
    A.step(r ? `Attach (${pts[u]}) for ${best[u]}. Total: ${total}.` : `Start the tree at (${pts[u]}).`, A.graph('points', nodes, edges, { hl: Object.fromEntries(pts.map((_, i) => [i, i === u ? 'cur' : inT[i] ? 'ok' : ''])) }), A.arr('cheapest link to the tree', best.map((b, i) => (inT[i] ? '✓' : b))));
  }
  A.step(`Minimum total cost: ${total}.`, A.text('Result', total, 'ok'));
}
A.scenario('Five points', '[[0,0],[2,2],[3,10],[5,2],[7,0]]', () => run([[0, 0], [2, 2], [3, 10], [5, 2], [7, 0]]));
""",
        ),
    ],
)
