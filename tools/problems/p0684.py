"""684. Redundant Connection"""

PROBLEM = dict(
    num=684,
    slug='redundant-connection',
    title='Redundant Connection',
    diff='Medium',
    topic='Graph General',
    spec=r"""
A tree on nodes `1..n` had one extra edge added. Given the `n` edges, return an edge that can be removed so the graph becomes a tree; if
several work, return the one that appears last in the input.

**Example**
```
[[1,2],[1,3],[2,3]]                 → [2,3]
[[1,2],[2,3],[3,4],[1,4],[1,5]]     → [1,4]
```

**Constraints**
* `3 <= n <= 1000`
""",
    test=r"""
static RedundantConnection solution;

TEST(examples) {
    expectEqual({2, 3}, solution.findRedundantConnection({{1, 2}, {1, 3}, {2, 3}}));
    expectEqual({1, 4}, solution.findRedundantConnection({{1, 2}, {2, 3}, {3, 4}, {1, 4}, {1, 5}}));
}
""",
    versions=[
        dict(
            name='Search a way before each edge',
            idea='An edge is superfluous if its ends are already connected.',
            approach=r"""
**Depth-first search per edge.** Before adding an edge, look for a way between its two ends in the graph so far. The first edge with such a way closes the only circle, and it is the last one of the circle in the input.

* Time: **O(n²)** — a search over up to `n` edges for each edge.
* Space: **O(n)** — neighbour lists and marks.
""",
            code=r"""
class RedundantConnection {
public:
    std::vector<int> findRedundantConnection(const std::vector<std::vector<int>>& edges) {
        std::vector<std::vector<int>> graph(edges.size() + 1);
        for (const std::vector<int>& edge : edges) {
            std::vector<bool> seen(graph.size());
            if (connected(graph, edge[0], edge[1], seen)) return edge;
            graph[edge[0]].push_back(edge[1]);
            graph[edge[1]].push_back(edge[0]);
        }
        return {};
    }

private:
    bool connected(const std::vector<std::vector<int>>& graph, int node, int goal, std::vector<bool>& seen) {
        if (node == goal) return true;
        seen[node] = true;
        for (int next : graph[node])
            if (!seen[next] && connected(graph, next, goal, seen)) return true;
        return false;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(E, P) {
  const N = P.map(([x, y], i) => ({ id: i + 1, label: String(i + 1), x, y })), G = {}, T = []; const V = (h, x) => A.graph('graph', N, [...T.map(e => [e[0], e[1]]), ...x], { hl: h }); A.step('Add the edges one after the other.', V({}, [])); for (const [a, b] of E) { const S = new Set(), f = (x, W) => { if (x === b) return [...W, x]; S.add(x); for (const y of G[x] || []) if (!S.has(y)) { const r = f(y, [...W, x]); if (r) return r; } return null; }, w = f(a, []); A.step(w ? `${a} and ${b} are already connected by ${w.join('–')}.` : `No way from ${a} to ${b}: add the edge.`, V(w ? Object.fromEntries(w.map(x => [x, 'bad'])) : { ...Object.fromEntries([...S].map(x => [x, 'sel'])), [a]: 'cur', [b]: 'cur' }, [[a, b, '', w ? 'bad' : 'ok']])); if (w) { A.step(`Remove ${a}–${b}.`, A.arr('Result', [a, b])); return; } (G[a] ??= []).push(b); (G[b] ??= []).push(a); T.push([a, b]); }
}
A.scenario('Circle of four', 'five edges', () => run([[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]], [[140, 50], [260, 50], [260, 160], [140, 160], [40, 50]]));
""",
        ),
        dict(
            name='Union-find',
            idea='Union-find: the first edge whose endpoints are already connected closes the cycle.',
            approach=r"""
**Disjoint sets.** Process edges in order; `union(a, b)` fails exactly when `a` and `b` already share a root, so that edge is redundant
(and it is the last edge of the cycle in input order). Path compression and union by size keep operations nearly O(1).

* Time: **O(n·α(n))** — essentially linear.
* Space: **O(n)** — the parent array.
""",
            code=r"""
class RedundantConnection {
    std::vector<int> parent;
    std::vector<int> size;

    int find(int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    }

public:
    std::vector<int> findRedundantConnection(const std::vector<std::vector<int>>& edges) {
        int n = std::ssize(edges);
        parent = std::vector<int>(n + 1);
        size = std::vector<int>(n + 1);
        for (int i = 0; i <= n; ++i) {
            parent[i] = i;
            size[i] = 1;
        }
        for (const std::vector<int>& e : edges) {
            int a = find(e[0]), b = find(e[1]);
            if (a == b) return e;
            if (size[a] < size[b]) {
                int t = a;
                a = b;
                b = t;
            }
            parent[b] = a;
            size[a] += size[b];
        }
        return {};
    }
};
""",
            trace=r"""
function run(edges) {
  const n = edges.length, par = [...Array(n + 1).keys()];
  const find = x => (par[x] === x ? x : (par[x] = find(par[x])));
  const nodes = [...Array(n)].map((_, i) => ({ id: i + 1, label: i + 1 }));
  const shown = [];
  for (const [a, b] of edges) {
    const ra = find(a), rb = find(b);
    if (ra === rb) { A.step(`${a} and ${b} are already in the same group. Edge [${a},${b}] closes a cycle: it is redundant.`, A.graph('graph', nodes, shown.concat([[a, b, '', 'bad']]), { hl: { [a]: 'bad', [b]: 'bad' } }), A.text('Result', `[${a},${b}]`, 'ok')); return; }
    par[rb] = ra; shown.push([a, b, '', 'ok']);
    A.step(`Edge [${a},${b}] joins two different groups. Merge them.`, A.graph('graph', nodes, shown, { hl: Object.fromEntries(nodes.map(x => [x.id, find(x.id) === find(a) ? 'sel' : ''])) }), A.arr('parent', par.slice(1)));
  }
}
A.scenario('Cycle 1-2-3-4', '[[1,2],[2,3],[3,4],[1,4],[1,5]]', () => run([[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]]));
""",
        ),
    ],
)
