"""785. Is Graph Bipartite?"""

PROBLEM = dict(
    num=785,
    slug='is-graph-bipartite',
    title='Is Graph Bipartite?',
    diff='Medium',
    topic='Graph General',
    spec=r"""
`graph[u]` lists the neighbours of node `u` in an undirected graph (possibly disconnected). Return `true` if the nodes can be split into two
sets so that every edge joins nodes from different sets.

**Example**
```
[[1,2,3],[0,2],[0,1,3],[0,2]] → false
[[1,3],[0,2],[1,3],[0,2]]     → true
```

**Constraints**
* `1 <= n <= 100`
""",
    test=r"""
static IsGraphBipartite solution;

TEST(examples) {
    expectFalse(solution.isBipartite({{1, 2, 3}, {0, 2}, {0, 1, 3}, {0, 2}}));
    expectTrue(solution.isBipartite({{1, 3}, {0, 2}, {1, 3}, {0, 2}}));
    expectTrue(solution.isBipartite({{}, {2}, {1}}));
}
""",
    versions=[
        dict(
            name='Union-find',
            idea='All neighbours of a node must be on the same side.',
            approach=r"""
**Join the opposite side.** For each node, join all its neighbours into one group. If a node is in the same group as one of its neighbours, both would need the same color, which is impossible. No colors need to be stored.

* Time: **O(V + E)** — nearly constant work per edge, thanks to path shortening.
* Space: **O(V)** — one parent per node.
""",
            code=r"""
class IsGraphBipartite {
public:
    bool isBipartite(const std::vector<std::vector<int>>& graph) {
        std::vector<int> parent(graph.size());
        for (int i = 0; i < std::ssize(parent); ++i) parent[i] = i;
        for (int node = 0; node < std::ssize(graph); ++node) {
            for (int next : graph[node]) {
                if (find(parent, node) == find(parent, next)) return false;
                parent[find(parent, next)] = find(parent, graph[node][0]);
            }
        }
        return true;
    }

private:
    int find(std::vector<int>& parent, int x) {
        while (parent[x] != x) x = parent[x] = parent[parent[x]];
        return x;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(G, P) {
  const F = G.map((_, i) => i), f = x => (F[x] === x ? x : f(F[x])), N = P.map(([x, y], i) => ({ id: i, label: String(i), x, y })), E = []; G.forEach((l, i) => l.forEach(j => i < j && E.push([i, j]))); const V = h => [A.graph('graph', N, E, { hl: h }), A.arr('group of each node', F.map((_, i) => f(i)))]; A.step('Neighbours of a node must be on the same side.', V({})); for (let i = 0; i < G.length; i++) { for (const j of G[i]) { if (f(i) === f(j)) { A.step(`${i} and its neighbour ${j} are in one group: a contradiction.`, V({ [i]: 'bad', [j]: 'bad' })); A.step('Not bipartite.', A.text('Result', false, 'bad')); return; } F[f(j)] = f(G[i][0]); } A.step(`Join the neighbours of ${i}: ${G[i].join(', ')}.`, V({ [i]: 'cur', ...Object.fromEntries(G[i].map(j => [j, 'ok'])) })); } A.step('No node is in the group of a neighbour.', A.text('Result', true, 'ok'));
}
const Q = [[70, 40], [250, 40], [250, 160], [70, 160]];
A.scenario('Square', 'four nodes in a circle', () => run([[1, 3], [0, 2], [1, 3], [0, 2]], Q));
A.scenario('Triangle inside', 'square with a diagonal', () => run([[1, 2, 3], [0, 2], [0, 1, 3], [0, 2]], Q));
""",
        ),
        dict(
            name='BFS two-colouring',
            idea='Two-colour the graph with BFS; an edge between two nodes of the same colour means it is not bipartite.',
            approach=r"""
**Colouring.** For every uncoloured node, start a BFS, colouring it 1 and each neighbour the opposite colour. A neighbour that already has
the same colour proves an odd cycle.

* Time: **O(V + E)** — each node and edge once.
* Space: **O(V)** — colours and queue.
""",
            code=r"""
class IsGraphBipartite {
public:
    bool isBipartite(const std::vector<std::vector<int>>& graph) {
        int n = std::ssize(graph);
        std::vector<int> color(n);  // 0 = uncoloured, 1 / -1 = the two sides
        for (int s = 0; s < n; ++s) {
            if (color[s] != 0) continue;
            color[s] = 1;
            std::queue<int> queue;
            queue.push(s);
            while (!queue.empty()) {
                int u = queue.front();
                queue.pop();
                for (int v : graph[u]) {
                    if (color[v] == color[u]) return false;
                    if (color[v] == 0) {
                        color[v] = -color[u];
                        queue.push(v);
                    }
                }
            }
        }
        return true;
    }
};
""",
            trace=r"""
function run(g) {
  const n = g.length, nodes = g.map((_, i) => ({ id: i, label: i })), edges = []; g.forEach((ns, u) => ns.forEach(v => u < v && edges.push([u, v])));
  const color = new Array(n).fill(0);
  const hl = () => Object.fromEntries(color.map((c, i) => [i, c === 1 ? 'sel' : c === -1 ? 'alt' : '']));
  for (let s = 0; s < n; s++) {
    if (color[s]) continue; color[s] = 1; const q = [s];
    A.step(`Colour node ${s} blue and spread outward, alternating colours.`, A.graph('graph', nodes, edges, { hl: hl() }));
    while (q.length) { const u = q.shift(); for (const v of g[u]) { if (color[v] === color[u]) { A.step(`Nodes ${u} and ${v} are joined but have the same colour: not bipartite.`, A.graph('graph', nodes, edges.map(e => [...e, '', (e[0] === u && e[1] === v) || (e[0] === v && e[1] === u) ? 'bad' : '']), { hl: { ...hl(), [u]: 'bad', [v]: 'bad' } }), A.text('Result', 'false', 'bad')); return; } if (!color[v]) { color[v] = -color[u]; q.push(v); A.step(`Node ${v} gets the opposite colour of ${u}.`, A.graph('graph', nodes, edges, { hl: hl() })); } } }
  }
  A.step('Every edge joins a blue node and a purple node: bipartite.', A.graph('graph', nodes, edges, { hl: hl() }), A.text('Result', 'true', 'ok'));
}
A.scenario('Bipartite square', '[[1,3],[0,2],[1,3],[0,2]]', () => run([[1, 3], [0, 2], [1, 3], [0, 2]]));
A.scenario('Triangle inside', '[[1,2,3],[0,2],[0,1,3],[0,2]]', () => run([[1, 2, 3], [0, 2], [0, 1, 3], [0, 2]]));
""",
        ),
    ],
)
