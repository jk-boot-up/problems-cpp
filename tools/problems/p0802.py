"""802. Find Eventual Safe States"""

PROBLEM = dict(
    num=802,
    slug='find-eventual-safe-states',
    title='Find Eventual Safe States',
    diff='Medium',
    topic='Graph DFS',
    spec=r"""
A node of a directed graph is safe if every path from it ends at a node without outgoing edges. Return all safe nodes in increasing order.

**Example**
```
[[1,2],[2,3],[5],[0],[5],[],[]]  → [2,4,5,6]
[[1,2,3,4],[1,2],[3,4],[0,4],[]] → [4]
```

**Constraints**
* `1 <= n <= 10^4`, up to `4 * 10^4` edges
""",
    test=r"""
static EventualSafeStates solution;

TEST(examples) {
    expectEqual({2, 4, 5, 6}, solution.eventualSafeNodes({{1, 2}, {2, 3}, {5}, {0}, {5}, {}, {}}));
    expectEqual({4}, solution.eventualSafeNodes({{1, 2, 3, 4}, {1, 2}, {3, 4}, {0, 4}, {}}));
    expectEqual({}, solution.eventualSafeNodes({{0}}));
}
""",
    versions=[
        dict(
            name='Peel from the end',
            idea='Start at the nodes without outgoing edges and go backwards.',
            approach=r"""
**Reverse topological order.** A node is safe once all its outgoing edges lead to safe nodes. Count the open edges and reverse the graph. Each safe node lowers the count of its predecessors; at 0 they are safe too.

* Time: **O(n + e)** — each node and edge once.
* Space: **O(n + e)** — the reversed graph.
""",
            code=r"""
class EventualSafeStates {
public:
    std::vector<int> eventualSafeNodes(const std::vector<std::vector<int>>& graph) {
        int n = std::ssize(graph);
        std::vector<std::vector<int>> before(n);
        std::vector<int> open(n);
        std::queue<int> safe;
        for (int i = 0; i < n; ++i) {
            open[i] = std::ssize(graph[i]);
            for (int j : graph[i]) before[j].push_back(i);
            if (open[i] == 0) safe.push(i);
        }
        while (!safe.empty())
            for (int i : before[takeFront(safe)])
                if (--open[i] == 0) safe.push(i);
        std::vector<int> out;
        for (int i = 0; i < n; ++i)
            if (open[i] == 0) out.push_back(i);
        return out;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(G) {
  const n = G.length, N = G.map((_, i) => ({ id: i, label: i, x: Math.round(190 + 140 * Math.sin(2 * Math.PI * i / n)), y: Math.round(145 - 110 * Math.cos(2 * Math.PI * i / n)) })), E = G.flatMap((l, i) => l.map(j => [i, j])), o = G.map(l => l.length), Q = o.map((_, i) => i).filter(i => !o[i]); const V = u => [A.graph('graph', N, E, { directed: true, hl: { ...Object.fromEntries(o.map((x, i) => [i, x ? '' : 'ok'])), ...(u === undefined ? {} : { [u]: 'cur' }) } }), A.arr('open edges', o)]; A.step(`No outgoing edges: ${Q.join(', ')}. They are safe.`, V()); while (Q.length) { const x = Q.shift(), nw = [], p = []; G.forEach((l, i) => { if (l.includes(x)) { p.push(i); if (!--o[i]) { nw.push(i); Q.push(i); } } }); A.step(p.length ? `${x} is safe: one open edge fewer for ${p.join(', ')}${nw.length ? `. Now safe: ${nw.join(', ')}` : ''}.` : `Nothing leads to ${x}.`, V(x)); } const r = o.map((_, i) => i).filter(i => !o[i]); A.step(`Safe nodes: ${r.join(', ')}.`, A.arr('Result', r));
}
A.scenario('A cycle of three', '7 nodes', () => run([[1, 2], [2, 3], [5], [0], [5], [], []]));
""",
        ),
        dict(
            name='DFS with three colours',
            idea='A node on the current path that is met again lies on a cycle; everything leading to it is unsafe.',
            approach=r"""
**White, grey, black.** A node is grey while its search is running. Meeting a grey node means a cycle, so the node stays grey for ever, and so does everyone who reaches it. If all neighbours are safe, the node becomes black. Each node is examined once.

* Time: **O(n + e)** — each node and edge once.
* Space: **O(n)** — colours and recursion.
""",
            code=r"""
class EventualSafeStates {
public:
    std::vector<int> eventualSafeNodes(const std::vector<std::vector<int>>& graph) {
        std::vector<int> color(graph.size());  // 0 new, 1 on the path or unsafe, 2 safe
        std::vector<int> out;
        for (int i = 0; i < std::ssize(graph); ++i)
            if (safe(graph, i, color)) out.push_back(i);
        return out;
    }

private:
    bool safe(const std::vector<std::vector<int>>& graph, int u, std::vector<int>& color) {
        if (color[u] > 0) return color[u] == 2;
        color[u] = 1;
        for (int v : graph[u])
            if (!safe(graph, v, color)) return false;
        color[u] = 2;
        return true;
    }
};
""",
            trace=r"""
function run(G) {
  const n = G.length, N = G.map((_, i) => ({ id: i, label: i, x: Math.round(190 + 140 * Math.sin(2 * Math.PI * i / n)), y: Math.round(145 - 110 * Math.cos(2 * Math.PI * i / n)) })), E = G.flatMap((l, i) => l.map(j => [i, j])), c = {}; const V = u => A.graph('graph', N, E, { directed: true, hl: { ...Object.fromEntries(Object.entries(c).map(([k, v]) => [k, v === 2 ? 'ok' : v === 3 ? 'bad' : 'sel'])), ...(u === undefined ? {} : { [u]: 'cur' }) } }); A.step('Search from every node. Green means safe, red unsafe.', V()); const f = u => { if (c[u]) return c[u] === 2; c[u] = 1; A.step(`Visit ${u}.`, V(u)); for (const v of G[u]) { const seen = c[v]; if (!f(v)) { c[u] = 3; A.step(seen === 1 ? `${v} is still on the path: a cycle. ${u} is unsafe.` : `${v} is unsafe, so ${u} is too.`, V(u)); return false; } } c[u] = 2; A.step(G[u].length ? `All ways from ${u} are safe.` : `${u} has no outgoing edge: safe.`, V(u)); return true; }; const o = []; for (let i = 0; i < n; i++) if (f(i)) o.push(i); A.step(`Safe nodes: ${o.join(', ') || 'none'}.`, A.arr('Result', o));
}
A.scenario('A cycle of three', '7 nodes', () => run([[1, 2], [2, 3], [5], [0], [5], [], []]));
A.scenario('Only one safe node', '5 nodes', () => run([[1, 2, 3, 4], [1, 2], [3, 4], [0, 4], []]));
""",
        ),
    ],
)
