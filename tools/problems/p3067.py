"""3067. Count Pairs of Connectable Servers in a Weighted Tree Network"""

PROBLEM = dict(
    num=3067,
    slug='count-pairs-of-connectable-servers-in-a-weighted-tree-network',
    title='Count Pairs of Connectable Servers in a Weighted Tree Network',
    diff='Medium',
    topic='Tree',
    spec=r"""
A tree connects the servers `0 … n-1` with weighted edges. Two servers `a < b`, both different from `c`, are connectable through `c` if their distances to `c` are divisible by `signalSpeed` and their ways to `c` share no edge. Return the number of such pairs for each `c`.

**Example**
```
[[0,1,1],[1,2,5],[2,3,13],[3,4,9],[4,5,2]], speed = 1 → [0,4,6,6,4,0]
[[0,6,3],[6,5,3],[0,3,1],[3,2,7],[3,1,6],[3,4,2]], speed = 3 → [2,0,0,0,0,0,2]
```

**Constraints**
* `2 <= n <= 1000`
""",
    test=r"""
static ConnectableServers solution;

TEST(examples) {
    expectEqual({0, 4, 6, 6, 4, 0},
                solution.countPairsOfConnectableServers({{0, 1, 1}, {1, 2, 5}, {2, 3, 13}, {3, 4, 9}, {4, 5, 2}}, 1));
    expectEqual({2, 0, 0, 0, 0, 0, 2}, solution.countPairsOfConnectableServers(
                                           {{0, 6, 3}, {6, 5, 3}, {0, 3, 1}, {3, 2, 7}, {3, 1, 6}, {3, 4, 2}}, 3));
    expectEqual({0, 0}, solution.countPairsOfConnectableServers({{0, 1, 4}}, 2));
}
""",
    versions=[
        dict(
            name='Distances between all servers',
            idea='Test every pair for every center.',
            approach=r"""
**Triangle test.** In a tree, `c` lies on the way between `a` and `b` exactly if `d(a,c) + d(c,b) = d(a,b)`. A search from each server gives all distances.

* Time: **O(n³)** — all triples.
* Space: **O(n²)** — the distances.
""",
            code=r"""
class ConnectableServers {
public:
    std::vector<int> countPairsOfConnectableServers(const std::vector<std::vector<int>>& edges, int signalSpeed) {
        int n = std::ssize(edges) + 1;
        std::vector<std::vector<std::vector<int>>> graph(n);
        for (const std::vector<int>& e : edges) {
            graph[e[0]].push_back({e[1], e[2]});
            graph[e[1]].push_back({e[0], e[2]});
        }
        std::vector<std::vector<int>> d(n, std::vector<int>(n));
        for (int i = 0; i < n; ++i) measure(graph, i, -1, 0, d[i]);
        std::vector<int> count(n);
        for (int c = 0; c < n; ++c) {
            for (int a = 0; a < n; ++a) {
                if (a == c || d[a][c] % signalSpeed != 0) continue;
                for (int b = a + 1; b < n; ++b)
                    if (b != c && d[c][b] % signalSpeed == 0 && d[a][c] + d[c][b] == d[a][b]) ++count[c];
            }
        }
        return count;
    }

private:
    void measure(const std::vector<std::vector<std::vector<int>>>& graph, int node, int parent, int distance,
                 std::vector<int>& row) {
        row[node] = distance;
        for (const std::vector<int>& e : graph[node])
            if (e[0] != parent) measure(graph, e[0], node, distance + e[1], row);
    }
};
""",
            tc='n3',
            sc='n2',
            trace=r"""
function run(E, s, P) {
  const n = E.length + 1, C = new Array(n).fill(0), N = P.map(([x, y], i) => ({ id: i, x, y })), D = [...Array(n)].map((_, i) => { const r = new Array(n).fill(0); const f = (u, p, d) => { r[u] = d; for (const [a, b, w] of E) { const v = a === u ? b : b === u ? a : -1; if (v >= 0 && v !== p) f(v, u, d + w); } }; f(i, -1, 0); return r; }); A.step('First measure all distances.', A.graph('servers', N, E), A.grid('distance', D)); for (let c = 0; c < n; c++) for (let a = 0; a < n; a++) for (let b = a + 1; b < n; b++) { if (a === c || b === c) continue; const t = D[a][c] + D[c][b] === D[a][b], o = t && D[a][c] % s === 0 && D[c][b] % s === 0; if (o) C[c]++; A.step(`Center ${c}, servers ${a} and ${b}: ${D[a][c]} + ${D[c][b]} and ${D[a][b]}: ${t ? (o ? 'fits' : 'a distance is not divisible') : `${c} is not between them`}.`, A.graph('servers', N, E, { hl: { [a]: o ? 'ok' : 'bad', [b]: o ? 'ok' : 'bad', [c]: 'cur' } }), A.arr('count', C)); } A.step('All centers are done.', A.arr('Result', C));
}
A.scenario('Speed 2', '4 servers', () => run([[0, 1, 2], [1, 2, 4], [1, 3, 3]], 2, [[50, 60], [150, 100], [250, 60], [150, 190]]));
""",
        ),
        dict(
            name='Branch by branch',
            idea='For each center, count the servers with a fitting distance in every branch and multiply.',
            approach=r"""
**Different branches.** The ways share no edge exactly if `a` and `b` lie in different branches of `c`. A depth-first search counts the fitting servers in each branch. Each new branch with `x` servers forms `x · before` pairs with the branches already counted.

* Time: **O(n²)** — one complete search per center.
* Space: **O(n)** — lists and recursion depth.
""",
            code=r"""
class ConnectableServers {
    std::vector<std::vector<std::vector<int>>> graph;
    int speed = 0;

public:
    std::vector<int> countPairsOfConnectableServers(const std::vector<std::vector<int>>& edges, int signalSpeed) {
        int n = std::ssize(edges) + 1;
        speed = signalSpeed;
        graph.clear();
        for (int i = 0; i < n; ++i) graph.emplace_back();
        for (const std::vector<int>& e : edges) {
            graph[e[0]].push_back({e[1], e[2]});
            graph[e[1]].push_back({e[0], e[2]});
        }
        std::vector<int> count(n);
        for (int c = 0; c < n; ++c) {
            int before = 0;
            for (const std::vector<int>& e : graph[c]) {
                int branch = fitting(e[0], c, e[1]);
                count[c] += before * branch;
                before += branch;
            }
        }
        return count;
    }

private:
    int fitting(int node, int parent, int distance) {
        int found = distance % speed == 0 ? 1 : 0;
        for (const std::vector<int>& e : graph[node])
            if (e[0] != parent) found += fitting(e[0], node, distance + e[1]);
        return found;
    }
};
""",
            trace=r"""
function run(E, s, P) {
  const n = E.length + 1, C = new Array(n).fill(''), N = P.map(([x, y], i) => ({ id: i, x, y })); const nb = u => E.flatMap(([a, b, w]) => (a === u ? [[b, w]] : b === u ? [[a, w]] : [])); A.step(`Distances must be divisible by ${s}.`, A.graph('servers', N, E)); for (let c = 0; c < n; c++) { let b = 0, t = 0; C[c] = 0; const h = { [c]: 'cur' }, T = []; for (const [v, w] of nb(c)) { let x = 0; const f = (u, p, d) => { const o = d % s === 0; if (o) x++; h[u] = o ? 'ok' : 'sel'; for (const [q, e] of nb(u)) if (q !== p) f(q, u, d + e); }; f(v, c, w); t += b * x; b += x; T.push(x); } C[c] = t; A.step(`Center ${c}: ${T.length > 1 ? `branches with ${T.join(', ')} fitting servers give ${t} pair${t === 1 ? '' : 's'}` : 'only one branch, no pair'}.`, A.graph('servers', N, E, { hl: h }), A.arr('count', C, { hl: { [c]: 'cur' } })); } A.step('All centers are done.', A.arr('Result', C));
}
A.scenario('Speed 3', '7 servers', () => run([[0, 6, 3], [6, 5, 3], [0, 3, 1], [3, 2, 7], [3, 1, 6], [3, 4, 2]], 3, [[200, 60], [330, 170], [230, 250], [230, 150], [130, 230], [60, 130], [110, 40]]));
A.scenario('Every distance fits', '4 servers', () => run([[0, 1, 1], [1, 2, 5], [1, 3, 2]], 1, [[50, 60], [150, 100], [250, 60], [150, 190]]));
""",
        ),
    ],
)
