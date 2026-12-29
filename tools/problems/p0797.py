"""797. All Paths From Source to Target"""

PROBLEM = dict(
    num=797,
    slug='all-paths-from-source-to-target',
    title='All Paths From Source to Target',
    diff='Medium',
    topic='Backtracking',
    spec=r"""
Given a **DAG** of `n` nodes where `graph[i]` lists the nodes reachable from `i`, return every path from node `0` to node `n - 1`, in any order.

**Example**
```
[[1,2],[3],[3],[]]           → [[0,1,3],[0,2,3]]
[[4,3,1],[3,2,4],[3],[4],[]] → [[0,4],[0,3,4],[0,1,3,4],[0,1,2,3,4],[0,1,4]]
```

**Constraints**
* `2 <= n <= 15`; no cycles.
""",
    test=r"""
static AllPathsSourceTarget solution;

TEST(examples) {
    expectEqual({{0, 1, 3}, {0, 2, 3}}, solution.allPathsSourceTarget({{1, 2}, {3}, {3}, {}}));
    expectEqual(5, std::ssize(solution.allPathsSourceTarget({{4, 3, 1}, {3, 2, 4}, {3}, {4}, {}})));
}
""",
    versions=[
        dict(
            name='DFS with backtracking',
            idea='DFS from node 0 over the DAG, recording the path whenever it reaches node n − 1.',
            approach=r"""
**Backtracking.** Extend the path with each next node; at `n - 1`, record a copy. No visited set is needed because the graph has no cycles.

* Time: **O(2ⁿ · n)** — up to 2ⁿ⁻² paths, each copied in O(n).
* Space: **O(n)** — the path and recursion.
""",
            code=r"""
class AllPathsSourceTarget {
public:
    std::vector<std::vector<int>> allPathsSourceTarget(const std::vector<std::vector<int>>& graph) {
        std::vector<std::vector<int>> out;
        std::vector<int> path = {0};
        dfs(graph, 0, path, out);
        return out;
    }

private:
    void dfs(const std::vector<std::vector<int>>& graph, int u, std::vector<int>& path,
             std::vector<std::vector<int>>& out) {
        if (u == std::ssize(graph) - 1) {
            out.push_back(path);
            return;
        }
        for (int v : graph[u]) {
            path.push_back(v);
            dfs(graph, v, path, out);
            path.pop_back();
        }
    }
};
""",
            trace=r"""
function run(g) {
  const n = g.length, nodes = g.map((_, i) => ({ id: i, label: i })), edges = g.flatMap((ns, u) => ns.map(v => [u, v])), out = [], path = [0];
  (function dfs(u) {
    if (u === n - 1) { out.push('[' + path + ']'); A.step(`Reached ${u}: record path ${path.join(' → ')}.`, A.graph('DAG', nodes, edges.map(([a, b]) => [a, b, '', path.some((x, i) => x === a && path[i + 1] === b) ? 'ok' : '']), { directed: true, hl: Object.fromEntries(path.map(x => [x, 'ok'])) }), A.arr('paths', out)); return; }
    for (const v of g[u]) { path.push(v); dfs(v); path.pop(); }
  })(0);
  A.step(`${out.length} paths.`, A.arr('paths', out));
}
A.scenario('Five nodes', '[[4,3,1],[3,2,4],[3],[4],[]]', () => run([[4, 3, 1], [3, 2, 4], [3], [4], []]));
""",
        ),
        dict(
            name='Queue of paths',
            idea='Extend all unfinished paths step by step.',
            approach=r"""
**Breadth-first.** The queue contains whole paths. A path at the target is finished; any other one is copied for each following node. The graph has no circles, so every path ends. Short paths are found first, but all unfinished ones are kept in memory.

* Time: **O(2ⁿ · n)** — up to 2ⁿ⁻² paths, each copied in O(n).
* Space: **O(2ⁿ · n)** — the paths in the queue.
""",
            code=r"""
class AllPathsSourceTarget {
public:
    std::vector<std::vector<int>> allPathsSourceTarget(const std::vector<std::vector<int>>& graph) {
        std::vector<std::vector<int>> out;
        std::queue<std::vector<int>> queue;
        queue.push({0});
        while (!queue.empty()) {
            std::vector<int> path = std::move(queue.front());
            queue.pop();
            int last = path.back();
            if (last == std::ssize(graph) - 1) out.push_back(path);
            for (int next : graph[last]) {
                std::vector<int> longer = path;
                longer.push_back(next);
                queue.push(std::move(longer));
            }
        }
        return out;
    }
};
""",
            tc='exp',
            sc='exp',
            trace=r"""
function run(G, P) {
  const N = P.map(([x, y], i) => ({ id: i, label: String(i), x, y })), E = G.flatMap((l, a) => l.map(b => [a, b])), Q = [[0]], O = []; const V = (p, c) => [A.graph('graph', N, E.map(([a, b]) => [a, b, '', p && p.some((x, i) => x === a && p[i + 1] === b) ? c : '']), { directed: true, hl: p ? Object.fromEntries(p.map(x => [x, c])) : {} }), A.arr('queue', Q.map(q => q.join('→')), { noIdx: true }), A.arr('finished', O.map(q => q.join('→')), { noIdx: true })]; A.step('The first path contains only node 0.', V()); while (Q.length) { const p = Q.shift(), l = p.at(-1), d = l === G.length - 1; if (d) O.push(p); G[l].forEach(n => Q.push([...p, n])); A.step(d ? `${p.join('→')} is finished.` : G[l].length ? `Extend ${p.join('→')} by ${G[l].join(' and ')}.` : `${p.join('→')} is a dead end.`, V(p, d ? 'ok' : 'cur')); } A.step(`${O.length} path${O.length === 1 ? '' : 's'}.`, A.arr('Result', O.map(q => q.join('→')), { noIdx: true }));
}
A.scenario('Two paths', 'four nodes', () => run([[1, 2], [3], [3], []], [[50, 100], [150, 40], [150, 160], [250, 100]]));
A.scenario('Five paths', 'five nodes', () => run([[4, 3, 1], [3, 2, 4], [3], [4], []], [[50, 100], [130, 30], [230, 30], [230, 170], [310, 100]]));
""",
        ),
    ],
)
