"""1192. Critical Connections in a Network"""

PROBLEM = dict(
    num=1192,
    slug='critical-connections-in-a-network',
    title='Critical Connections in a Network',
    diff='Hard',
    topic='Graph DFS',
    spec=r"""
`n` servers form a connected network. A connection is critical if removing it cuts some server off from another. Return all critical connections in any order.

**Example**
```
n = 4, [[0,1],[1,2],[2,0],[1,3]] → [[1,3]]
n = 2, [[0,1]]                   → [[0,1]]
```

**Constraints**
* `2 <= n <= 10^5`, up to `10^5` connections
""",
    test=r"""
static CriticalConnections solution;

static void check(const std::string& expected, int n, const std::vector<std::vector<int>>& edges) {
    std::vector<std::vector<int>> in;
    for (const std::vector<int>& e : edges) in.push_back({e[0], e[1]});
    std::vector<std::string> got;
    for (const std::vector<int>& e : solution.criticalConnections(n, in))
        got.push_back(std::to_string(std::min(e[0], e[1])) + "-" + std::to_string(std::max(e[0], e[1])));
    std::sort(got.begin(), got.end());
    expectEqual(expected, join(got, " "));
}

TEST(examples) {
    check("1-3", 4, {{0, 1}, {1, 2}, {2, 0}, {1, 3}});
    check("0-1", 2, {{0, 1}});
    check("", 3, {{0, 1}, {1, 2}, {2, 0}});
    check("2-3", 6, {{0, 1}, {1, 2}, {2, 0}, {2, 3}, {3, 4}, {4, 5}, {5, 3}});
}
""",
    versions=[
        dict(
            name='Remove each connection',
            idea='Leave out one edge at a time and check whether the network is still connected.',
            approach=r"""
**Direct test.** For each edge, run a graph search without it. If not every server is reached, the edge is critical.

* Time: **O(e · (n + e))** — one search per edge.
* Space: **O(n + e)** — adjacency lists.
""",
            code=r"""
class CriticalConnections {
public:
    std::vector<std::vector<int>> criticalConnections(int n, const std::vector<std::vector<int>>& connections) {
        std::vector<std::vector<int>> adj(n);
        for (const std::vector<int>& c : connections) {
            adj[c[0]].push_back(c[1]);
            adj[c[1]].push_back(c[0]);
        }
        std::vector<std::vector<int>> critical;
        for (const std::vector<int>& c : connections) {
            std::vector<bool> seen(n);
            std::stack<int> stack;
            stack.push(0);
            seen[0] = true;
            int reached = 1;
            while (!stack.empty()) {
                int u = stack.top();
                stack.pop();
                for (int v : adj[u]) {
                    bool removed = (u == c[0] && v == c[1]) || (u == c[1] && v == c[0]);
                    if (removed || seen[v]) continue;
                    seen[v] = true;
                    ++reached;
                    stack.push(v);
                }
            }
            if (reached < n) critical.push_back(c);
        }
        return critical;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(n, E, pos) {
  const N = pos.map(([x, y], i) => ({ id: i, x, y })), B = []; A.step('Remove each connection in turn.', A.graph('network', N, E));
  E.forEach((e, k) => { const R = E.filter((_, i) => i !== k), s = new Set([0]), q = [0]; while (q.length) { const u = q.pop(); R.forEach(([a, b]) => { const v = a === u ? b : b === u ? a : -1; if (v >= 0 && !s.has(v)) { s.add(v); q.push(v); } }); } const c = s.size < n; if (c) B.push(e); A.step(`Without ${e.join('–')}: ${s.size} of ${n} servers are reached from 0. ${c ? 'Critical.' : 'Not critical.'}`, A.graph('network', N, R, { hl: Object.fromEntries([...Array(n).keys()].map(i => [i, s.has(i) ? 'ok' : 'bad'])) })); });
  A.step(`Critical: ${B.map(b => b.join('–')).join(', ')}.`, A.text('Result', JSON.stringify(B), 'ok'));
}
A.scenario('A loop and a tail', '4 servers', () => run(4, [[0, 1], [1, 2], [2, 0], [1, 3]], [[60, 60], [200, 60], [130, 170], [330, 60]]));
""",
        ),
        dict(
            name="Tarjan's bridges",
            idea='A tree edge is a bridge if nothing below it has a second way back up.',
            approach=r"""
**Discovery time and lowest reach.** Number the nodes in DFS order. `low[u]` is the smallest number reachable from the subtree of `u` using at most one edge that is not in the DFS tree. For a tree edge `u → v`, `low[v] > order[u]` means the subtree of `v` cannot get back
to `u` or above without this edge: it is a bridge.

* Time: **O(n + e)** — one depth-first search.
* Space: **O(n + e)** — adjacency lists and recursion.
""",
            code=r"""
class CriticalConnections {
    std::vector<std::vector<int>> adj;
    std::vector<int> order;
    std::vector<int> low;
    int time = 0;
    std::vector<std::vector<int>> bridges;

public:
    std::vector<std::vector<int>> criticalConnections(int n, const std::vector<std::vector<int>>& connections) {
        adj = {};
        for (int i = 0; i < n; ++i) adj.emplace_back();
        for (const std::vector<int>& c : connections) {
            adj[c[0]].push_back(c[1]);
            adj[c[1]].push_back(c[0]);
        }
        order = std::vector<int>(n);
        low = std::vector<int>(n);
        time = 0;
        bridges = {};
        dfs(0, -1);
        return bridges;
    }

private:
    void dfs(int u, int parent) {
        order[u] = low[u] = ++time;
        for (int v : adj[u]) {
            if (v == parent) continue;
            if (order[v] == 0) dfs(v, u);
            low[u] = std::min(low[u], low[v]);
            if (low[v] > order[u]) bridges.push_back({u, v});
        }
    }
};
""",
            trace=r"""
function run(n, E, pos) {
  const N = pos.map(([x, y], i) => ({ id: i, x, y })), o = {}, low = {}, B = []; let t = 0; const V = hl => [A.graph('network', N, E.map(e => [...e, '', B.some(b => b.includes(e[0]) && b.includes(e[1])) ? 'bad' : '']), { hl }), A.map('order / low', Object.fromEntries(Object.keys(o).map(k => [k, `${o[k]} / ${low[k]}`])))]; A.step('Number the servers in the order of a depth-first search.', V({}));
  const f = (u, p) => { o[u] = low[u] = ++t; A.step(`Visit ${u} as number ${t}.`, V({ [u]: 'cur' })); for (const [a, b] of E) { const v = a === u ? b : b === u ? a : -1; if (v < 0 || v === p) continue; if (!o[v]) { f(v, u); low[u] = Math.min(low[u], low[v]); if (low[v] > o[u]) { B.push([u, v]); A.step(`${v} reaches nothing earlier than ${low[v]}, which is after ${u} (${o[u]}): ${u}–${v} is critical.`, V({ [u]: 'cur', [v]: 'bad' })); } else A.step(`${v} can get back to number ${low[v]}: the edge ${u}–${v} is not critical.`, V({ [u]: 'cur', [v]: 'ok' })); } else if (o[v] < o[u]) { low[u] = Math.min(low[u], o[v]); A.step(`${u} has another way back to ${v}: low becomes ${low[u]}.`, V({ [u]: 'cur', [v]: 'alt' })); } } }; f(0, -1);
  A.step(`Critical: ${B.map(b => b.join('–')).join(', ') || 'none'}.`, V({}), A.text('Result', JSON.stringify(B), 'ok'));
}
A.scenario('A loop and a tail', '4 servers', () => run(4, [[0, 1], [1, 2], [2, 0], [1, 3]], [[60, 60], [200, 60], [130, 170], [330, 60]]));
A.scenario('Two loops joined by a bridge', '6 servers', () => run(6, [[0, 1], [1, 2], [2, 0], [2, 3], [3, 4], [4, 5], [5, 3]], [[50, 50], [50, 190], [150, 120], [270, 120], [370, 50], [370, 190]]));
""",
        ),
    ],
)
